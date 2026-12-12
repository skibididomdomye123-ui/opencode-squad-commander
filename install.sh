#!/usr/bin/env bash
# Install squad-commander skill + agents into OpenCode.
# Usage:
#   ./install.sh                 # project-local (.opencode here)
#   ./install.sh global          # all projects (~/.config/opencode)
#   ./install.sh project /path/to/.opencode
set -euo pipefail

SCOPE="${1:-project}"
SRC_ROOT="$(cd "$(dirname "$0")" && pwd)/.opencode"

if [ -n "${2:-}" ]; then
  DEST="$2"
elif [ "$SCOPE" = "global" ]; then
  DEST="$HOME/.config/opencode"
else
  DEST="$(pwd)/.opencode"
fi

for dir in skills agents commands; do
  mkdir -p "$DEST/$dir"
  cp -R "$SRC_ROOT/$dir/." "$DEST/$dir/"
  echo "installed $dir -> $DEST/$dir"
done

echo
echo "Done. In OpenCode run /reload (or start a new session), then try:"
echo "  /squad add a comments feature to this app"
echo "Files with the same name in the destination were overwritten."
