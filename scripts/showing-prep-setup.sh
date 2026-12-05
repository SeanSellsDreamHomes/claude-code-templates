#!/bin/bash
# showing-prep-setup.sh
# SessionStart hook for the "showing-prep" skill.
#
# Every session (cloud or local) this:
#   1. Installs the skill into $HOME/.claude/skills/showing-prep so Claude can
#      discover and trigger it ("prep showing folder for [address]").
#   2. Installs the Python deps build_proof.py + the packet pipeline need.
#
# It is idempotent and fast-skips when everything is already present, so the
# cost on an already-provisioned session (or a warm cloud snapshot) is ~0.
#
# Runs as a SessionStart hook (see .claude/settings.json). Never fails the
# session: all steps are best-effort and it always exits 0.

set -u

# --- locate the skill source in the repo -----------------------------------
# Prefer the hook-provided project dir; fall back to this script's location.
REPO_ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
SRC="$REPO_ROOT/skills/showing-prep"
DEST="$HOME/.claude/skills/showing-prep"

if [ ! -f "$SRC/SKILL.md" ]; then
  echo "[showing-prep] source not found at $SRC — skipping" >&2
  exit 0
fi

# --- 1. sync skill files into the discoverable skills dir -------------------
# Only copy when the destination is missing or older than the source, so warm
# sessions are a no-op.
if [ ! -f "$DEST/SKILL.md" ] || [ "$SRC/SKILL.md" -nt "$DEST/SKILL.md" ]; then
  mkdir -p "$DEST"
  if command -v rsync >/dev/null 2>&1; then
    rsync -a --delete "$SRC"/ "$DEST"/ && echo "[showing-prep] skill synced -> $DEST"
  else
    rm -rf "$DEST" && mkdir -p "$DEST" && cp -a "$SRC"/. "$DEST"/ \
      && echo "[showing-prep] skill copied -> $DEST"
  fi
else
  echo "[showing-prep] skill already current at $DEST"
fi

# --- 2. ensure Python deps are present -------------------------------------
# Fast-skip: if every module already imports, install nothing.
if python3 -c "import weasyprint, pypdf, cv2, PIL, fitz" >/dev/null 2>&1; then
  echo "[showing-prep] python deps already satisfied"
else
  echo "[showing-prep] installing python deps..."
  python3 -m pip install --quiet --disable-pip-version-check \
    -r "$SRC/requirements.txt" \
    && echo "[showing-prep] python deps installed" \
    || echo "[showing-prep] WARNING: pip install failed — run 'pip install -r $SRC/requirements.txt' manually" >&2
fi

exit 0
