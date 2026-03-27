import json
import os
from datetime import datetime, timedelta
from pathlib import Path

import click
import httpx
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
    return httpx.Client(
        base_url=base_url,
        headers={"PRIVATE-TOKEN": token},
        timeout=30,
    )


def fetch_commits(
    client: httpx.Client,
    project_path: str,
    since: datetime,
    until: datetime,
    author: str | None = None,
) -> list[dict]:
    encoded = project_path.replace("/", "%2F")
    commits = []
    page = 1

    while True:
        params: dict = {
            "since": since.isoformat(),
            "until": until.isoformat(),
            "per_page": 100,
            "page": page,
        }
        if author:
            params["author"] = author

        resp = client.get(f"/api/v4/projects/{encoded}/repository/commits", params=params)
        resp.raise_for_status()

        batch = resp.json()
        if not batch:
            break

        for c in batch:
            commits.append({
                "id": c["short_id"],
                "date": c["created_at"][:10],
                "author": c["author_name"],
                "message": c["title"],
                "body": c.get("message", "").replace(c["title"], "").strip(),
            })

        if len(batch) < 100:
            break
        page += 1

    return commits


@click.command()
@click.option(
    "--projects",
    "-p",
    multiple=True,
    required=True,
    help="GitLab project path，例如 group/repo，可重複使用",
)
@click.option(
    "--months",
    "-m",
    default=6,
    show_default=True,
    help="往回抓幾個月的 commits",
)
@click.option(
    "--output-dir",
    default="input/commits",
    show_default=True,
    help="輸出目錄",
)
def fetch(projects: tuple[str, ...], months: int, output_dir: str):
    """從 GitLab 抓取近期 commits，儲存至 input/commits/"""
    until = datetime.now()
    since = until - timedelta(days=months * 30)
    author = os.getenv("GITLAB_USERNAME") or None

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    with get_client() as client:
        for project in projects:
            with Progress(
                SpinnerColumn(),
                TextColumn(f"[cyan]Fetching[/cyan] {project} ..."),
                transient=True,
                console=console,
            ) as progress:
                progress.add_task("fetch")
                try:
                    commits = fetch_commits(client, project, since, until, author)
                except httpx.HTTPStatusError as e:
                    console.print(f"[red]Error fetching {project}: {e.response.status_code}[/red]")
                    continue

            safe_name = project.replace("/", "__")
            dest = out / f"{safe_name}.json"
            dest.write_text(
                json.dumps(
                    {
                        "project": project,
                        "since": since.date().isoformat(),
                        "until": until.date().isoformat(),
                        "total": len(commits),
                        "commits": commits,
                    },
                    ensure_ascii=False,
                    indent=2,
                )
            )
            console.print(f"[green]✓[/green] {project}: {len(commits)} commits → {dest}")
