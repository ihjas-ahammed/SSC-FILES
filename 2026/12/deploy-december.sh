#!/usr/bin/env bash
# Deploy the December / active GATE project(s) to Firebase project flow-research-26.
# Separate from SSC-V2-SEM5-PHY/apps/tools/deploy.sh (that one replaces the whole
# live site at ssc-data-science-qm and must not be used for this).
#
# Ships:
#   /study-plan-gate-v2/                      STUDY-PLAN-GATE-V2/study-plan-gate-v2.html
#   /STUDY-PLAN-GATE-V1/syllabus/...pdf       the module PDFs the V2 page links to
#   /STUDY-PLAN-GATE-V1/PYQ/DA20xx*.pdf       the PYQ PDFs the V2 page links to
# The V2 page reaches the PDFs with ../STUDY-PLAN-GATE-V1/..., so the layout is kept.
#   /study-plan-gate-v3/                      STUDY-PLAN-GATE-V3/index.html + pyq/ (question images)
#   /week2-day1/                              week2/DAY1/prototype/day1.html (build it with make_day1.py)
#   /phy/week1/                               STUDY-PLAN-V8/week1/game/index.html (Week 1 Days 2-3 study game;
#                                             build with game/make_theory.py, game/make_content.py and
#                                             gamify-duo build.py). Its theory images load from GitHub raw
#                                             (main), so push game/theory/ before deploying.
#   /miles/                                   the Miles web app: build/web of the miles repo
#                                             (build it there with tool/build_web.sh, base href /miles/)
#   /review/gate/                             STUDY-PLAN-GATE-V1/dec/stage1/week2-review/review_material.html
#                                             (with PWA manifest, service worker and icons)
# V3 loads its PDFs from GitHub raw (main), so push STUDY-PLAN-GATE-V3 before deploying.
#
# Usage:  ./deploy-december.sh            stage and deploy
#         ./deploy-december.sh --prepare DIR   stage only, into DIR
# Requires: firebase login as ihjas.two@gmail.com (checked below).
set -euo pipefail

[ -d "$HOME/.npm-global/bin" ] && PATH="$HOME/.npm-global/bin:$PATH"

PROJECT="flow-research-26"
ACCOUNT="ihjas.two@gmail.com"
HERE="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
PREV="$HERE/../11"

V1="$HERE/STUDY-PLAN-GATE-V1"
[ -d "$V1" ] || V1="$PREV/STUDY-PLAN-GATE-V1"

V2="$HERE/STUDY-PLAN-GATE-V2"
[ -d "$V2" ] || V2="$PREV/STUDY-PLAN-GATE-V2"
PAGE="$V2/study-plan-gate-v2.html"

V3="$HERE/STUDY-PLAN-GATE-V3"
[ -d "$V3" ] || V3="$PREV/STUDY-PLAN-GATE-V3"

DAY1="$HERE/week2/DAY1/prototype/day1.html"
[ -f "$DAY1" ] || DAY1="$PREV/week2/DAY1/prototype/day1.html"

PHY_W1="$HERE/STUDY-PLAN-V8/week1/game/index.html"

PREPARE_DIR=""
if [ "${1:-}" = "--prepare" ]; then
  PREPARE_DIR="${2:?--prepare needs a directory}"
fi

command -v firebase >/dev/null || { echo "firebase CLI not on PATH (try ~/.npm-global/bin)" >&2; exit 1; }
[ -f "$PAGE" ] || { echo "missing $PAGE" >&2; exit 1; }

TMP="$(mktemp -d "${TMPDIR:-/tmp}/.deploy-december.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
PUB="$TMP/public"
mkdir -p "$PUB/study-plan-gate-v2"
cp "$PAGE" "$PUB/study-plan-gate-v2/index.html"

[ -f "$V3/index.html" ] || { echo "missing $V3/index.html (run build.py)" >&2; exit 1; }
mkdir -p "$PUB/study-plan-gate-v3"
cp "$V3/index.html" "$PUB/study-plan-gate-v3/index.html"
cp -r "$V3/pyq" "$PUB/study-plan-gate-v3/pyq"
rm -f "$PUB/study-plan-gate-v3/pyq/index.json"

# Week 2 Day 1 study page (one self-contained HTML file).
[ -f "$DAY1" ] || { echo "missing $DAY1 (run week2/DAY1/prototype/make_day1.py)" >&2; exit 1; }
mkdir -p "$PUB/week2-day1"
cp "$DAY1" "$PUB/week2-day1/index.html"

# CU-FYUGP Physics Week 1 study game (one HTML file; its theory images come from GitHub raw).
[ -f "$PHY_W1" ] || { echo "missing $PHY_W1 (build it in STUDY-PLAN-V8/week1/game)" >&2; exit 1; }
mkdir -p "$PUB/phy/week1"
cp "$PHY_W1" "$PUB/phy/week1/index.html"

# Miles web app (Flutter). Built in the miles repo with base href /miles/;
# sign-in is required, so hosting it here exposes no data.
MILES_WEB="${MILES_WEB:-$HOME/Documents/GitHub/miles/build/web}"
[ -f "$MILES_WEB/index.html" ] || { echo "missing $MILES_WEB (run tool/build_web.sh in the miles repo)" >&2; exit 1; }
grep -q '<base href="/miles/"' "$MILES_WEB/index.html" || { echo "$MILES_WEB was not built with --base-href /miles/" >&2; exit 1; }
cp -r "$MILES_WEB" "$PUB/miles"

# Week 2 Review interactive book (installable PWA / Chrome app) — published at /week/review/ and /review/gate/.
REVIEW_DIR="$HERE/STUDY-PLAN-GATE-V1/dec/stage1/week2-review"
[ -f "$REVIEW_DIR/review_material.html" ] || { echo "missing $REVIEW_DIR/review_material.html (run build_review_html.py)" >&2; exit 1; }
for dest in "$PUB/review/gate" "$PUB/week/review"; do
  mkdir -p "$dest"
  cp "$REVIEW_DIR/review_material.html" "$dest/index.html"
  for f in manifest.webmanifest sw.js icon.svg icon-192.png icon-512.png icon-maskable-192.png icon-maskable-512.png; do
    [ -f "$REVIEW_DIR/$f" ] || { echo "missing $REVIEW_DIR/$f" >&2; exit 1; }
    cp "$REVIEW_DIR/$f" "$dest/$f"
  done
done
sed -i 's|/review/gate|/week/review|g' "$PUB/week/review/manifest.webmanifest"

# Copy every V1 file the page links to, keeping its folder layout.
# The links are percent-encoded (e.g. "calculus%20and%20optimization"), so decode them.
COUNT=0
while IFS= read -r ENC; do
  REL="$(python3 -I -c 'import sys,urllib.parse; print(urllib.parse.unquote(sys.argv[1]))' "$ENC")"
  SRC="$V1/$REL"
  [ -f "$SRC" ] || { echo "ERROR: linked file missing: $SRC" >&2; exit 1; }
  mkdir -p "$PUB/STUDY-PLAN-GATE-V1/$(dirname "$REL")"
  cp "$SRC" "$PUB/STUDY-PLAN-GATE-V1/$REL"
  COUNT=$((COUNT+1))
done < <(grep -o '\.\./STUDY-PLAN-GATE-V1/[^"#) ]*\.pdf' "$PAGE" | sed 's|^\.\./STUDY-PLAN-GATE-V1/||' | sort -u)
echo "Staged $COUNT linked PDFs from STUDY-PLAN-GATE-V1."

cat > "$TMP/firebase.json" <<'JSON'
{ "hosting": { "public": "public",
  "ignore": ["firebase.json", "**/.*"],
  "headers": [
    { "source": "**/*.html", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "**/", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/miles/**/*.@(js|json)", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/review/gate/sw.js", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/review/gate/manifest.webmanifest", "headers": [{ "key": "Cache-Control", "value": "no-cache" }, { "key": "Content-Type", "value": "application/manifest+json; charset=utf-8" }] },
    { "source": "/week/review/sw.js", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/week/review/manifest.webmanifest", "headers": [{ "key": "Cache-Control", "value": "no-cache" }, { "key": "Content-Type", "value": "application/manifest+json; charset=utf-8" }] }
  ] } }
JSON
echo '{ "projects": { "default": "flow-research-26" } }' > "$TMP/.firebaserc"

if [ -n "$PREPARE_DIR" ]; then
  mkdir -p "$PREPARE_DIR"
  cp -r "$TMP/." "$PREPARE_DIR/"
  echo "Prepared hosting files in $PREPARE_DIR (no deployment)."
  exit 0
fi

# Refuse to deploy from the wrong account: the project lives under $ACCOUNT only.
ACTIVE="$(firebase login:list 2>/dev/null | sed -n 's/^Logged in as //p' | head -1)"
if [ "$ACTIVE" != "$ACCOUNT" ]; then
  echo "Active Firebase account is '$ACTIVE', expected '$ACCOUNT'." >&2
  echo "Switch with: firebase login:use $ACCOUNT" >&2
  exit 1
fi

echo "Publishing $(find "$PUB" -type f | wc -l) files to $PROJECT ..."
cd "$TMP"
firebase deploy --only hosting --project "$PROJECT"

echo ""
echo "Study plan GATE V2: https://$PROJECT.web.app/study-plan-gate-v2/"
echo "Study plan GATE V3: https://$PROJECT.web.app/study-plan-gate-v3/"
echo "Week 2 Day 1:       https://$PROJECT.web.app/week2-day1/"
echo "Physics Week 1:     https://$PROJECT.web.app/phy/week1/"
echo "Miles (web app):     https://$PROJECT.web.app/miles/"
echo "Week 2 Review (app): https://$PROJECT.web.app/week/review/ (and /review/gate/)"
