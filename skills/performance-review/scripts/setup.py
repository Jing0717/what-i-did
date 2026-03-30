# /// script
# requires-python = ">=3.11"
# ///

"""
建立 performance-review pipeline 所需的目錄結構。
請從專案根目錄執行：uv run skills/performance-review/scripts/setup.py
"""

from pathlib import Path


DIRS = [
    "input/commits",
    "input/issues",
    "input/notes",
    "output/summary/monthly",
]

GITIGNORE_BLOCK = """
# performance-review
.env
input/commits/*.yaml
input/issues/*.yaml
input/notes/*.md
output/
"""


def main():
    root = Path.cwd()

    # 建立目錄
    for d in DIRS:
        path = root / d
        path.mkdir(parents=True, exist_ok=True)
        print(f"✓ {d}/")

    # 更新或建立 .gitignore
    gitignore = root / ".gitignore"
    existing = gitignore.read_text() if gitignore.exists() else ""

    if "performance-review" not in existing:
        with gitignore.open("a") as f:
            f.write(GITIGNORE_BLOCK)
        print("✓ .gitignore updated")
    else:
        print("– .gitignore already configured")

    print("\nSetup complete. Next steps:")
    print("  1. Copy skills/performance-review/assets/CLAUDE.md.example → CLAUDE.md")
    print("  2. Run fetch-gitlab to populate input/commits/")
    print("  3. Run fetch-redmine to populate input/issues/")
    print("  4. (Optional) Add personal notes to input/notes/")


if __name__ == "__main__":
    main()
