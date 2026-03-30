#!/usr/bin/env bash
set -e

# 建立目錄
mkdir -p input/commits input/issues input/notes output/summary/monthly
echo "✓ input/commits/"
echo "✓ input/issues/"
echo "✓ input/notes/"
echo "✓ output/summary/monthly/"

# 更新或建立 .gitignore
if grep -q "performance-review" .gitignore 2>/dev/null; then
    echo "– .gitignore already configured"
else
    cat >> .gitignore <<'EOF'

# performance-review
.env
input/commits/*.yaml
input/issues/*.yaml
input/notes/*.md
output/
EOF
    echo "✓ .gitignore updated"
fi

echo ""
echo "Setup complete. Next steps:"
echo "  1. Copy skills/performance-review/assets/CLAUDE.md.example → CLAUDE.md"
echo "  2. Run fetch-gitlab or fetch-github to populate input/commits/"
echo "  3. Run fetch-redmine to populate input/issues/ (optional)"
echo "  4. (Optional) Add personal notes to input/notes/"
