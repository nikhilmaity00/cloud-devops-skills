#!/usr/bin/env bash
# Shared global skill installer. Python handles Windows junctions and POSIX links.
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if command -v python3 >/dev/null 2>&1; then
  exec python3 "$SCRIPT_DIR/scripts/install_skills.py" "$@"
fi
exec python "$SCRIPT_DIR/scripts/install_skills.py" "$@"
