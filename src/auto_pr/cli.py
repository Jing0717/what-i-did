import click
from auto_pr.fetch_gitlab import fetch


@click.group()
def main():
    """Auto Performance Review — 使用說明：

    \b
    1. 複製 .env.example 為 .env 並填入 GITLAB_TOKEN
    2. 執行 fetch 抓取 commits：
       uv run auto-pr fetch -p group/repo-a -p group/repo-b
    3. 把個人筆記放進 input/notes/notes.md
    4. 在此目錄下開啟 Claude Code：claude
    5. 使用 /summarize-project、/worthy-commits 等 skills 互動
    6. 使用 /generate-review-zh 產出中文 review
    """


main.add_command(fetch)
