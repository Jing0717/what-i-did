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
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise click.ClickException("GITHUB_TOKEN not set in .env")
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    return httpx.Client(
        base_url="https://api.github.com",
        headers=headers,
        timeout=30,
    )


def get_username(client: httpx.Client) -> str:
    username = os.getenv("GITHUB_USERNAME", "").strip()
    if username:
        return username
    resp = client.get("/user")
    resp.raise_for_status()
    return resp.json()["login"]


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


def fetch_repos_for_user(client: httpx.Client) -> list[str]:
    repos = paginate(client, "/user/repos", {"affiliation": "owner,collaborator,organization_member", "sort": "pushed"})
    return [r["full_name"] for r in repos]


def fetch_repos_in_org(client: httpx.Client, org: str) -> list[str]:
    repos = paginate(client, f"/orgs/{org}/repos")
    return [r["full_name"] for r in repos]


def fetch_commits(
    client: httpx.Client,
    repo: str,
    since: datetime,
    until: datetime,
    username: str,
) -> list[dict]:
    try:
        commits_raw = paginate(
            client,
            f"/repos/{repo}/commits",
            {
                "author": username,
                "since": since.isoformat() + "Z",
                "until": until.isoformat() + "Z",
            },
        )
    except httpx.HTTPStatusError as e:
        if e.response.status_code in (409, 404):
            return []
        raise

    result = []
    for c in commits_raw:
        commit = c.get("commit", {})
        title = commit.get("message", "").split("\n")[0].strip()
        body = "\n".join(commit.get("message", "").split("\n")[1:]).strip()
        entry: dict = {
            "id": c["sha"][:8],
            "date": commit.get("author", {}).get("date", "")[:10],
            "message": title,
        }
        if body:
            entry["body"] = body
        result.append(entry)
    return result


def save_commits(commits: list[dict], repo: str, since: datetime, until: datetime, out: Path) -> Path:
    safe_name = repo.replace("/", "__")
    dest = out / f"{safe_name}.yaml"
    data = {
        "project": repo,
        "since": since.date().isoformat(),
        "until": until.date().isoformat(),
        "total": len(commits),
        "commits": commits,
    }
    dest.write_text(yaml.dump(data, allow_unicode=True, sort_keys=False, default_flow_style=False))
    return dest


@click.command("fetch-github")
@click.option("--repos", "-r", multiple=True, help="指定 repo，格式 owner/repo（可重複）")
@click.option("--org", "-o", help="抓整個 GitHub org 下所有 repos")
@click.option("--mine", is_flag=True, help="抓所有你有權限的 repos")
@click.option("--months", "-m", default=6, show_default=True, help="往回抓幾個月的 commits")
@click.option("--output-dir", default="input/commits", show_default=True, help="輸出目錄")
def fetch_github(
    repos: tuple[str, ...],
    org: str | None,
    mine: bool,
    months: int,
    output_dir: str,
):
    """從 GitHub 抓取近期 commits，儲存至 input/commits/

    \b
    三種使用方式：
      指定 repo：  uv run --script fetch_github.py -r owner/repo-a -r owner/repo-b
      整個 org：   uv run --script fetch_github.py --org myorg
      我的全部：   uv run --script fetch_github.py --mine
    """
    if not repos and not org and not mine:
        raise click.UsageError("請指定 --repos、--org 或 --mine 其中一種")

    until = datetime.utcnow()
    since = until - timedelta(days=months * 30)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    with get_client() as client:
        username = get_username(client)
        console.print(f"[cyan]GitHub 使用者：[/cyan] {username}")

        all_repos: list[str] = list(repos)

        if org:
            console.print(f"[cyan]查詢 org[/cyan] {org} 下的所有 repos ...")
            try:
                org_repos = fetch_repos_in_org(client, org)
                console.print(f"  找到 {len(org_repos)} 個 repos")
                all_repos.extend(org_repos)
            except httpx.HTTPStatusError as e:
                raise click.ClickException(f"無法查詢 org {org}: {e.response.status_code}")

        if mine:
            console.print(f"[cyan]查詢[/cyan] {username} 有權限的所有 repos ...")
            try:
                member_repos = fetch_repos_for_user(client)
                console.print(f"  找到 {len(member_repos)} 個 repos")
                all_repos.extend(member_repos)
            except httpx.HTTPStatusError as e:
                raise click.ClickException(f"無法查詢 repos: {e.response.status_code}")

        all_repos = list(dict.fromkeys(all_repos))
        console.print(f"\n共 {len(all_repos)} 個 repos，抓 [bold]{username}[/bold] 的 commits ...\n")

        total_commits = 0
        for repo in all_repos:
            with Progress(
                SpinnerColumn(),
                TextColumn(f"[cyan]Fetching[/cyan] {repo}"),
                transient=True,
                console=console,
            ) as progress:
                progress.add_task("fetch")
                try:
                    commits = fetch_commits(client, repo, since, until, username)
                except httpx.HTTPStatusError as e:
                    console.print(f"[yellow]⚠[/yellow]  {repo}: skip ({e.response.status_code})")
                    continue

            if not commits:
                console.print(f"[dim]–  {repo}: 0 commits，略過[/dim]")
                continue

            dest = save_commits(commits, repo, since, until, out)
            total_commits += len(commits)
            console.print(f"[green]✓[/green]  {repo}: {len(commits)} commits → {dest}")

        console.print(f"\n[bold green]完成[/bold green]：共 {total_commits} 筆 commits")


if __name__ == "__main__":
    fetch_github()
