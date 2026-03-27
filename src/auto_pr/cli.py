import click
from auto_pr.fetch_gitlab import fetch
from auto_pr.fetch_redmine import fetch_redmine


@click.group()
def main():
    """Auto Performance Review — 使用說明：

    \b
    1. 複製 .env.example 為 .env 並填入金鑰
    2. 抓取資料：
       uv run auto-pr fetch-gitlab --group mygroup
       uv run auto-pr fetch-redmine
    3. 把個人筆記放進 input/notes/notes.md
    4. 在此目錄下開啟 Claude Code：claude
    5. 使用 /worthy-commits 等 skills 互動
    6. 使用 /generate-review-zh 產出中文 review
    """


main.add_command(fetch)
main.add_command(fetch_redmine)
