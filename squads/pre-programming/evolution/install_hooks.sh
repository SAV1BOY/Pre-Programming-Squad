#!/bin/sh
# Deploy the kernel-guard pre-commit into THIS squad's git repo (.git is at the repo root).
# Run once per clone: bash evolution/install_hooks.sh
HERE="$(cd "$(dirname "$0")" && pwd)"                 # squads/pre-programming/evolution
REPO="$(git -C "$HERE" rev-parse --show-toplevel)"
DEST="$REPO/.git/hooks/pre-commit"
cp "$HERE/hooks/pre-commit" "$DEST"
chmod +x "$DEST" 2>/dev/null
echo "Installed kernel-guard pre-commit -> $DEST"
echo "Verify now:"; "$(command -v python || command -v python3)" "$HERE/harness_lock.py" verify
