#!/usr/bin/env bash
# new-project.sh — scaffold a new project in this repo.
# Usage: ./scripts/new-project.sh <project-name> "<one-line description>"
# Example: ./scripts/new-project.sh portfolio-site "Personal portfolio website"
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NAME="${1:-}"
DESC="${2:-}"

if [[ -z "$NAME" ]]; then
  echo "Usage: $0 <project-name> \"<one-line description>\"" >&2
  exit 1
fi
if [[ ! "$NAME" =~ ^[a-z0-9][a-z0-9-]*$ ]]; then
  echo "Error: project name must be lowercase kebab-case (a-z, 0-9, '-'). Got: $NAME" >&2
  exit 1
fi

TARGET="$ROOT/projects/$NAME"
if [[ -e "$TARGET" ]]; then
  echo "Error: projects/$NAME already exists." >&2
  exit 1
fi

cp -R "$ROOT/templates/new-project" "$TARGET"
TODAY="$(date +%Y-%m-%d)"
# Fill template placeholders (portable sed: temp file, no GNU/BSD -i differences)
sed -i.bak -e "s/{{PROJECT_NAME}}/$NAME/g" -e "s/{{DATE}}/$TODAY/g" "$TARGET/README.md"
rm -f "$TARGET/README.md.bak"
if [[ -n "$DESC" ]]; then
  sed -i.bak "s|One-line description of what this project is and who it's for.|$DESC|" "$TARGET/README.md"
  rm -f "$TARGET/README.md.bak"
fi

INDEX="$ROOT/docs/PROJECT-INDEX.md"
if ! grep -q "projects/$NAME" "$INDEX"; then
  # On the first real project, drop the "(none yet)" placeholder row.
  if grep -q "(none yet)" "$INDEX"; then
    grep -v "(none yet)" "$INDEX" > "$INDEX.tmp" && mv "$INDEX.tmp" "$INDEX"
  fi
  # Insert the new row right after the table header separator (keeps the table contiguous).
  awk -v row="| [$NAME](projects/$NAME/) | ${DESC:-TODO: describe this project} | \`projects/$NAME/\` | scaffolded |" \
      '/^\|---/ && !inserted {print; print row; inserted=1; next} {print}' "$INDEX" > "$INDEX.tmp"
  mv "$INDEX.tmp" "$INDEX"
fi

echo "Created projects/$NAME/ (from templates/new-project/)"
echo "Next: fill in projects/$NAME/README.md, then build inside that folder."
echo "Registered in docs/PROJECT-INDEX.md"
