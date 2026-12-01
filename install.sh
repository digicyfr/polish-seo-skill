#!/usr/bin/env bash
# Install the seo-pl skill into your personal Claude skills folder.
set -euo pipefail

SRC="$(cd "$(dirname "$0")" && pwd)/skills/seo-pl"
DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/seo-pl"

if [ ! -f "$SRC/SKILL.md" ]; then
  echo "Cannot find $SRC/SKILL.md. Run this script from the repository." >&2
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "Warning: python3 not found. The skill's scripts need Python 3.9 or newer." >&2
fi

mkdir -p "$DEST"
# Copy the skill without test cases or caches; files removed upstream are removed here too.
rsync -a --delete --exclude evals --exclude __pycache__ --exclude .DS_Store "$SRC/" "$DEST/"

echo "Installed seo-pl to $DEST"
echo "Restart Claude Code (or start a new session), then ask for a Polish SEO audit."
