# /// script
# requires-python = ">=3.11"
# dependencies = ["httpx", "pyyaml", "python-dotenv", "rich", "click"]
# ///

import os
from datetime import datetime, timedelta
from pathlib import Path

import click
import httpx
import yaml
from dotenv import load_dotenv
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

load_dotenv()

console = Console()


def get_client() -> httpx.Client:
    token = os.getenv("GITLAB_TOKEN")
    if not token:
        raise click.ClickException("GITLAB_TOKEN not set in .env")
    base_url = os.getenv("GITLAB_URL", "https://gitlab.com")
    ssl_verify: bool | str = os.getenv("SSL_CA_BUNDLE") or False
    return httpx.Client(
        base_url=base_url,
        headers={"PRIVATE-TOKEN": token},
        timeout=30,
        verify=ssl_verify,
    )


def get_username() -> str:
    username = os.getenv("GITLAB_USERNAME", "").strip()
    if not username:
        raise click.ClickException("GITLAB_USERNAME not set in .env")
    return username


def get_authors() -> list[str]:
    authors_env = os.getenv("GITLAB_AUTHORS", "").strip()
    if authors_env:
        return [a.strip() for a in authors_env.split(",") if a.strip()]
    return [get_username()]


def paginate(client: httpx.Client, url: str, params: dict | None = None) -> list[dict]:
    results = []
    page = 1
    while True:
        resp = client.get(url, params={**(params or {}), "per_page": 100, "page": page})
        resp.raise_for_status()
        batch = resp.json()
        if not batch:
            break
        results.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return results


def fetch_projects_in_group(client: httpx.Client, group: str) -> list[str]:
    encoded = group.replace("/", "%2F")
    projects = paginate(client, f"/api/v4/groups/{encoded}/projects", {"include_subgroups": "true"})
    return [p["path_with_namespace"] for p in projects]


def fetch_member_projects(client: httpx.Client) -> list[str]:
    projects = paginate(client, "/api/v4/projects", {"membership": "true"})
    return [p["path_with_namespace"] for p in projects]


def fetch_commits(
    client: httpx.Client,
    project_path: str,
    since: datetime,
    until: datetime,
    authors: list[str],
) -> list[dict]:
    encoded = project_path.replace("/", "%2F")
    seen_ids: set[str] = set()
    result = []
    for author in authors:
        commits_raw = paginate(
            client,
            f"/api/v4/projects/{encoded}/repository/commits",
            {"since": since.isoformat(), "until": until.isoformat(), "author": author, "all": "true"},
        )
        for c in commits_raw:
            if c["short_id"] in seen_ids:
                continue
            seen_ids.add(c["short_id"])
            body = c.get("message", "").replace(c["title"], "").strip()
            entry: dict = {
                "id": c["short_id"],
                "date": c["created_at"][:10],
                "message": c["title"],
            }
            if body:
                entry["body"] = body
            result.append(entry)
    result.sort(key=lambda x: x["date"], reverse=True)
    return result


def save_commits(commits: list[dict], project: str, since: datetime, until: datetime, out: Path) -> Path:
    safe_name = project.replace("/", "__")
    dest = out / f"{safe_name}.yaml"
    data = {
        "project": project,
        "since": since.date().isoformat(),
        "until": until.date().isoformat(),
        "total": len(commits),
        "commits": commits,
    }
    dest.write_text(yaml.dump(data, allow_unicode=True, sort_keys=False, default_flow_style=False))
    return dest


@click.command("fetch-gitlab")
@click.option("--projects", "-p", multiple=True, help="指定 project path，例如 group/repo（可重複）")
@click.option("--group", "-g", help="抓整個 GitLab group 下所有 projects（含 subgroups）")
@click.option("--mine", is_flag=True, help="抓所有你有 membership 的 projects")
@click.option("--months", "-m", default=6, show_default=True, help="往回抓幾個月的 commits")
@click.option("--output-dir", default="input/commits", show_default=True, help="輸出目錄")
def fetch(
    projects: tuple[str, ...],
    group: str | None,
    mine: bool,
    months: int,
    output_dir: str,
):
    """從 GitLab 抓取近期 commits，儲存至 input/commits/

    \b
    三種使用方式：
      指定 repo：  uv run scripts/fetch_gitlab.py -p group/repo-a -p group/repo-b
      整個 group： uv run scripts/fetch_gitlab.py --group mygroup
      我的全部：   uv run scripts/fetch_gitlab.py --mine
    """
    if not projects and not group and not mine:
        raise click.UsageError("請指定 --projects、--group 或 --mine 其中一種")

    username = get_username()
    until = datetime.now()
    since = until - timedelta(days=months * 30)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    with get_client() as client:
        all_projects: list[str] = list(projects)

        if group:
            console.print(f"[cyan]查詢 group[/cyan] {group} 下的所有 projects ...")
            try:
                group_projects = fetch_projects_in_group(client, group)
                console.print(f"  找到 {len(group_projects)} 個 projects")
                all_projects.extend(group_projects)
            except httpx.HTTPStatusError as e:
                raise click.ClickException(f"無法查詢 group {group}: {e.response.status_code}")

        if mine:
            console.print(f"[cyan]查詢[/cyan] {username} 有 membership 的所有 projects ...")
            try:
                member_projects = fetch_member_projects(client)
                console.print(f"  找到 {len(member_projects)} 個 projects")
                all_projects.extend(member_projects)
            except httpx.HTTPStatusError as e:
                raise click.ClickException(f"無法查詢 membership projects: {e.response.status_code}")

        all_projects = list(dict.fromkeys(all_projects))
        authors = get_authors()
        console.print(f"\n共 {len(all_projects)} 個 projects，以 [bold]{', '.join(authors)}[/bold] 為 author 抓 commits ...\n")

        total_commits = 0
        for project in all_projects:
            with Progress(
                SpinnerColumn(),
                TextColumn(f"[cyan]Fetching[/cyan] {project}"),
                transient=True,
                console=console,
            ) as progress:
                progress.add_task("fetch")
                try:
                    commits = fetch_commits(client, project, since, until, authors)
                except httpx.HTTPStatusError as e:
                    console.print(f"[yellow]⚠[/yellow]  {project}: skip ({e.response.status_code})")
                    continue

            if not commits:
                console.print(f"[dim]–  {project}: 0 commits，略過[/dim]")
                continue

            dest = save_commits(commits, project, since, until, out)
            total_commits += len(commits)
            console.print(f"[green]✓[/green]  {project}: {len(commits)} commits → {dest}")

        console.print(f"\n[bold green]完成[/bold green]：共 {total_commits} 筆 commits")


if __name__ == "__main__":
    fetch()
