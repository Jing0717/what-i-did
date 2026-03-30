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
    api_key = os.getenv("REDMINE_API_KEY")
    if not api_key:
        raise click.ClickException("REDMINE_API_KEY not set in .env")
    base_url = os.getenv("REDMINE_URL")
    if not base_url:
        raise click.ClickException("REDMINE_URL not set in .env")
    ssl_verify: bool | str = os.getenv("SSL_CA_BUNDLE") or False
    return httpx.Client(
        base_url=base_url.rstrip("/"),
        headers={"X-Redmine-API-Key": api_key},
        timeout=30,
        verify=ssl_verify,
    )


def fetch_parent_subjects(client: httpx.Client, parent_ids: set[int]) -> dict[int, str]:
    """批次查詢 parent issue 的 subject，回傳 {id: subject}。"""
    result = {}
    for pid in parent_ids:
        try:
            resp = client.get(f"/issues/{pid}.json")
            resp.raise_for_status()
            result[pid] = resp.json()["issue"]["subject"]
        except httpx.HTTPStatusError:
            result[pid] = f"#{pid}"
    return result


def fetch_created_issues(client: httpx.Client, since: datetime) -> list[dict]:
    raw_issues = []
    offset = 0

    while True:
        resp = client.get(
            "/issues.json",
            params={
                "author_id": "me",
                "created_on": f">={since.date().isoformat()}",
                "status_id": "*",
                "limit": 100,
                "offset": offset,
            },
        )
        resp.raise_for_status()
        data = resp.json()

        batch = data.get("issues", [])
        if not batch:
            break

        raw_issues.extend(batch)
        offset += len(batch)
        if offset >= data.get("total_count", 0):
            break

    parent_ids = {
        issue["parent"]["id"]
        for issue in raw_issues
        if issue.get("parent")
    }
    parent_subjects = fetch_parent_subjects(client, parent_ids) if parent_ids else {}

    issues = []
    for issue in raw_issues:
        parent_key = f"#{issue['parent']['id']} {parent_subjects.get(issue['parent']['id'], '')}".strip() if issue.get("parent") else "no_story"
        entry: dict = {
            "id": issue["id"],
            "date": issue["created_on"][:10],
            "subject": issue["subject"],
            "status": issue["status"]["name"],
            "_group_key": parent_key,
            "_project": issue["project"]["name"],
        }
        desc = (issue.get("description") or "").strip()
        if desc:
            entry["description"] = desc
        issues.append(entry)

    return issues


@click.command("fetch-redmine")
@click.option("--months", "-m", default=6, show_default=True, help="往回抓幾個月的 issues")
@click.option("--output-dir", default="input/issues", show_default=True, help="輸出目錄")
def fetch_redmine(months: int, output_dir: str):
    """從 Redmine 抓取你建立的 issues，儲存至 input/issues/"""
    since = datetime.now() - timedelta(days=months * 30)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    with get_client() as client:
        with Progress(
            SpinnerColumn(),
            TextColumn("[cyan]Fetching[/cyan] Redmine issues ..."),
            transient=True,
            console=console,
        ) as progress:
            progress.add_task("fetch")
            try:
                issues = fetch_created_issues(client, since)
            except httpx.HTTPStatusError as e:
                raise click.ClickException(f"Redmine API 錯誤: {e.response.status_code}")

    groups: dict[str, list[dict]] = {}
    for issue in issues:
        groups.setdefault(issue["_group_key"], []).append(issue)

    meta = {
        "since": since.date().isoformat(),
        "until": datetime.now().date().isoformat(),
    }

    for story_key, group_issues in groups.items():
        project = group_issues[0].pop("_project")
        for i in group_issues[1:]:
            i.pop("_project", None)
        for issue in group_issues:
            issue.pop("_group_key", None)

        if story_key == "no_story":
            filename = "redmine_no_story.yaml"
            story_label = "（無所屬 User Story）"
        else:
            story_id = story_key.split(" ")[0].lstrip("#")
            slug = story_key.split(" ", 1)[1].lower().replace(" ", "-").replace("/", "-")[:40] if " " in story_key else story_id
            filename = f"redmine_story_{story_id}_{slug}.yaml"
            story_label = story_key

        dest = out / filename
        dest.write_text(
            yaml.dump(
                {
                    **meta,
                    "user_story": story_label,
                    "project": project,
                    "total": len(group_issues),
                    "issues": group_issues,
                },
                allow_unicode=True,
                sort_keys=False,
                default_flow_style=False,
            )
        )
        console.print(f"[green]✓[/green]  {story_label}: {len(group_issues)} issues → {dest}")

    console.print(f"\n[bold green]完成[/bold green]：共 {len(issues)} 筆 issues，{len(groups)} 個群組")


if __name__ == "__main__":
    fetch_redmine()
