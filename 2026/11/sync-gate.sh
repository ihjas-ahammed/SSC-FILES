#!/usr/bin/env bash
# Sync GATE V3 (STUDY-PLAN-GATE-V3, its own repo study-plan-gate) with GitHub.
#
# Steps:
#   1. commit any local edits in the V3 repo (AI Studio edits land here after a pull)
#   2. pull --rebase from GitHub, then push
#   3. record the new V3 commit in SSC-FILES and push SSC-FILES main
#
# Usage:  ./sync-gate.sh            sync only
#         ./sync-gate.sh --deploy   sync, rebuild V3, then deploy to flow-research-26
# Stops on a rebase conflict; resolve it in STUDY-PLAN-GATE-V3 and run again.
set -euo pipefail

HERE="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
SUB="$HERE/STUDY-PLAN-GATE-V3"
PARENT="$(git -C "$HERE" rev-parse --show-toplevel)"
REL="$(realpath --relative-to="$PARENT" "$SUB")"
STAMP="$(date +%Y-%m-%d_%H:%M)"
DEPLOY=0
[ "${1:-}" = "--deploy" ] && DEPLOY=1

[ -e "$SUB/.git" ] || { echo "submodule missing: $SUB (run: git submodule update --init)" >&2; exit 1; }
[ "$(git -C "$PARENT" branch --show-current)" = main ] || { echo "SSC-FILES is not on main; stopping" >&2; exit 1; }

commit_push_sub() {  # $1 = message
  if [ -n "$(git -C "$SUB" status --porcelain)" ]; then
    git -C "$SUB" add -A
    git -C "$SUB" commit -q -m "$1"
    echo "committed: $1"
  fi
}

record_pointer() {
  if [ -n "$(git -C "$PARENT" status --porcelain -- "$REL")" ]; then
    git -C "$PARENT" commit -q -m "sync(gate-v3): record study-plan-gate at $(git -C "$SUB" rev-parse --short HEAD)" -- "$REL"
    git -C "$PARENT" push -q origin main
    echo "SSC-FILES now points at $(git -C "$SUB" rev-parse --short HEAD)"
  else
    echo "SSC-FILES pointer unchanged"
  fi
}

echo "== V3 repo: $SUB"
commit_push_sub "sync: local edits $STAMP"
if ! git -C "$SUB" pull --rebase -q origin main; then
  echo "pull stopped on a conflict. Resolve in $SUB (git status), then run this again." >&2
  exit 1
fi
git -C "$SUB" push -q origin HEAD:main
echo "V3 repo at $(git -C "$SUB" rev-parse --short HEAD), in sync with GitHub"
record_pointer

if [ "$DEPLOY" = 1 ]; then
  echo "== rebuild V3"
  (cd "$SUB" && python3 build.py --no-cut >/dev/null)
  commit_push_sub "build: refresh index.html and app-data $STAMP"
  git -C "$SUB" push -q origin HEAD:main
  record_pointer
  echo "== deploy"
  (cd "$HERE" && PATH="$HOME/.npm-global/bin:$PATH" ./deploy-november.sh)
fi
