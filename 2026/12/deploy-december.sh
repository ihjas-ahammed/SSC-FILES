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
#   /physics/thermodynamics/module-1/         STUDY-PLAN-V8/week1/thermodynamics_module1/web/reader/ (CU-FYUGP Sem VI
#                                             Thermodynamics Module 1 interactive reader; build it with make_figures.py
#                                             and build_reader.py in that web/ folder), with manifest, sw.js, icons and z/ (image viewer copies).
#   /physics/thermodynamics-1/                thermo-rush/ (Thermo Rush: Module 1 recall game, one HTML file + its Q&A PDF;
#                                             rebuild with python3 make.py in thermo-rush/source).
#   /nanoscience/assignment-1/                nano-papers-game/index.html (Nanoscience & Technology assignment
#                                             papers quiz game, single static HTML file).
#   /miles/                                   the Miles web app: build/web of the miles repo
#                                             (build it there with tool/build_web.sh, base href /miles/). Pull Miles and compare its
#                                             version.json with the live one first: an old build here puts an old Miles online.
#   /review/gate/                             the current weekly review app: STUDY-PLAN-GATE-V1/dec/stage1/week4-review/app/
#                                             (build it with build_review_app.py there; PWA manifest, service worker, icons)
#   /review/gate-3/                           the Week 3 review app: STUDY-PLAN-GATE-V1/dec/stage1/week3-review/app/, moved off
#                                             /review/gate/ on 28 December 2026; saved answers stay (it has its own keys).
#   /review/gate-2/                           the Week 2 review book (week2-review/review_material.html), moved off
#                                             /review/gate/; also still at /week/review/. Each copy has its own manifest
#                                             scope and cache prefix, so the apps do not clear each other's caches.
#   /gate/today/                              the current GATE day's interactive reader: <day>/reader/ (build it with
#                                             build_reader.py in that day's folder) + any PDFs it links.
#                                             GATE_TODAY names the day folder (now week5/day4); change it for a new day.
#   /gate/week<W>/day<N>/                     earlier days' readers, listed in GATE_ARCHIVE (now week3/day2 to week5/day3). Each copy
#                                             gets its own manifest scope and service-worker cache name, so it does
#                                             not clash with /gate/today/; saved answers stay (each day has its own key).
#                                             From Week 3, Day 3 the reader is the book: textbook PDFs only on request.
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
NANO_A1="$HERE/nano-papers-game/index.html"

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

# CU-FYUGP Sem VI Thermodynamics Module 1 interactive reader (web edition of the special book).
THERMO_M1="$HERE/STUDY-PLAN-V8/week1/thermodynamics_module1/web/reader"
mkdir -p "$PUB/physics/thermodynamics/module-1"
for f in index.html manifest.webmanifest sw.js icon.svg icon-192.png icon-512.png icon-maskable-192.png icon-maskable-512.png; do
  [ -f "$THERMO_M1/$f" ] || { echo "missing $THERMO_M1/$f (run build_reader.py there)" >&2; exit 1; }
  cp "$THERMO_M1/$f" "$PUB/physics/thermodynamics/module-1/$f"
done
[ -d "$THERMO_M1/z" ] || { echo "missing $THERMO_M1/z (the image viewer copies; run build_reader.py)" >&2; exit 1; }
cp -r "$THERMO_M1/z" "$PUB/physics/thermodynamics/module-1/z"

# Thermo Rush: Thermodynamics Module 1 recall game (self-contained page and the PDF it links).
RUSH="$HERE/thermo-rush"
mkdir -p "$PUB/physics/thermodynamics-1"
for f in index.html Thermo_Module_1_QA.pdf; do
  [ -f "$RUSH/$f" ] || { echo "missing $RUSH/$f (unzip Thermo_Rush.zip into 2026/12/)" >&2; exit 1; }
  cp "$RUSH/$f" "$PUB/physics/thermodynamics-1/$f"
done

# Nanoscience & Technology assignment papers quiz game (one static HTML file).
[ -f "$NANO_A1" ] || { echo "missing $NANO_A1 (unzip nano-papers-game.zip into 2026/12/)" >&2; exit 1; }
mkdir -p "$PUB/nanoscience/assignment-1"
cp "$NANO_A1" "$PUB/nanoscience/assignment-1/index.html"

# Miles web app (Flutter). Built in the miles repo with base href /miles/;
# sign-in is required, so hosting it here exposes no data.
MILES_WEB="${MILES_WEB:-$HOME/Documents/GitHub/miles/build/web}"
[ -f "$MILES_WEB/index.html" ] || { echo "missing $MILES_WEB (run tool/build_web.sh in the miles repo)" >&2; exit 1; }
grep -q '<base href="/miles/"' "$MILES_WEB/index.html" || { echo "$MILES_WEB was not built with --base-href /miles/" >&2; exit 1; }
cp -r "$MILES_WEB" "$PUB/miles"

# Week 4 Review app (installable PWA) at /review/gate/: built by week4-review/build_review_app.py into week4-review/app/.
REVIEW4_DIR="$HERE/STUDY-PLAN-GATE-V1/dec/stage1/week4-review/app"
[ -f "$REVIEW4_DIR/index.html" ] || { echo "missing $REVIEW4_DIR/index.html (run build_review_app.py)" >&2; exit 1; }
mkdir -p "$PUB/review/gate"
for f in index.html manifest.webmanifest sw.js tex-svg.js sql-asm.js icon.svg icon-192.png icon-512.png icon-maskable-192.png icon-maskable-512.png; do
  [ -f "$REVIEW4_DIR/$f" ] || { echo "missing $REVIEW4_DIR/$f" >&2; exit 1; }
  cp "$REVIEW4_DIR/$f" "$PUB/review/gate/$f"
done
grep -q "'w4rev-gate-" "$PUB/review/gate/sw.js" || { echo "/review/gate/sw.js is not the Week 4 review worker" >&2; exit 1; }

# Week 3 Review app, moved to /review/gate-3/ with its own manifest scope and cache prefix ('w3rev-gate3-'):
# the Week 4 worker clears the old 'w3rev-gate-' caches.
REVIEW3_DIR="$HERE/STUDY-PLAN-GATE-V1/dec/stage1/week3-review/app"
[ -f "$REVIEW3_DIR/index.html" ] || { echo "missing $REVIEW3_DIR/index.html (run build_review_app.py)" >&2; exit 1; }
mkdir -p "$PUB/review/gate-3"
for f in index.html manifest.webmanifest sw.js tex-svg.js icon.svg icon-192.png icon-512.png icon-maskable-192.png icon-maskable-512.png; do
  [ -f "$REVIEW3_DIR/$f" ] || { echo "missing $REVIEW3_DIR/$f" >&2; exit 1; }
  cp "$REVIEW3_DIR/$f" "$PUB/review/gate-3/$f"
done
sed -i 's|/review/gate/|/review/gate-3/|g; s|"short_name": "GATE Review"|"short_name": "GATE Review 3"|' "$PUB/review/gate-3/manifest.webmanifest"
sed -i "s/ || k.indexOf('w2rev-gate-') === 0//; s|'w3rev-gate-|'w3rev-gate3-|g; s|scoped to /review/gate/|scoped to /review/gate-3/|" "$PUB/review/gate-3/sw.js"
grep -q "/review/gate/" "$PUB/review/gate-3/manifest.webmanifest" "$PUB/review/gate-3/sw.js" && { echo "the Week 3 copy still names /review/gate/" >&2; exit 1; }
grep -qE "'w[23]rev-gate-" "$PUB/review/gate-3/sw.js" && { echo "the Week 3 copy still uses the old cache prefix" >&2; exit 1; }

# Week 2 Review book, moved to /review/gate-2/ (and still at /week/review/). The copies get their own manifest
# scope and cache prefix ('w2rev-gate2-', 'w2rev-week-'): the worker at /review/gate/ clears the old 'w2rev-gate-' caches.
REVIEW_DIR="$HERE/STUDY-PLAN-GATE-V1/dec/stage1/week2-review"
[ -f "$REVIEW_DIR/review_material.html" ] || { echo "missing $REVIEW_DIR/review_material.html (run build_review_html.py)" >&2; exit 1; }
for dest in "$PUB/review/gate-2" "$PUB/week/review"; do
  mkdir -p "$dest"
  cp "$REVIEW_DIR/review_material.html" "$dest/index.html"
  for f in manifest.webmanifest sw.js icon.svg icon-192.png icon-512.png icon-maskable-192.png icon-maskable-512.png; do
    [ -f "$REVIEW_DIR/$f" ] || { echo "missing $REVIEW_DIR/$f" >&2; exit 1; }
    cp "$REVIEW_DIR/$f" "$dest/$f"
  done
done
sed -i 's|/review/gate/|/review/gate-2/|g' "$PUB/review/gate-2/manifest.webmanifest"
sed -i "s|'w2rev-gate-|'w2rev-gate2-|g; s|scoped to /review/gate/|scoped to /review/gate-2/|" "$PUB/review/gate-2/sw.js"
sed -i 's|/review/gate|/week/review|g' "$PUB/week/review/manifest.webmanifest"
sed -i "s|'w2rev-gate-|'w2rev-week-|g; s|scoped to /review/gate/|scoped to /week/review/|" "$PUB/week/review/sw.js"
grep -q '"/review/gate/"' "$PUB/review/gate-2/manifest.webmanifest" "$PUB/week/review/manifest.webmanifest" && { echo "a Week 2 copy still claims /review/gate/" >&2; exit 1; }
grep -q "'w2rev-gate-" "$PUB/review/gate-2/sw.js" "$PUB/week/review/sw.js" && { echo "a Week 2 copy still uses the old cache prefix" >&2; exit 1; }

# GATE today: the current day's interactive reader (same app family as /review/gate/) and any PDFs it links.
GATE_DAYS="$HERE/STUDY-PLAN-GATE-V1/dec/stage1"
GATE_TODAY="${GATE_TODAY:-$GATE_DAYS/week5/day4}"
GATE_ARCHIVE="${GATE_ARCHIVE:-week3/day2 week3/day3 week3/day4 week4/day1 week4/day2 week4/day3 week4/day4 week5/day1 week5/day2 week5/day3}"
[ -f "$GATE_TODAY/reader/index.html" ] || { echo "missing $GATE_TODAY/reader/index.html (run build_reader.py there)" >&2; exit 1; }
mkdir -p "$PUB/gate/today"
for f in index.html manifest.webmanifest sw.js icon.svg icon-192.png icon-512.png icon-maskable-192.png icon-maskable-512.png; do
  [ -f "$GATE_TODAY/reader/$f" ] || { echo "missing $GATE_TODAY/reader/$f" >&2; exit 1; }
  cp "$GATE_TODAY/reader/$f" "$PUB/gate/today/$f"
done
# from Week 4, Day 3 the page draws the formulas of the notes with its own copy of MathJax
if grep -q "tex-svg.js" "$GATE_TODAY/reader/index.html"; then cp "$GATE_TODAY/reader/tex-svg.js" "$PUB/gate/today/tex-svg.js"; fi
# from Week 5, Day 1 a page with an SQL box brings its own copy of SQLite
if grep -q "sql-asm.js" "$GATE_TODAY/reader/index.html"; then cp "$GATE_TODAY/reader/sql-asm.js" "$PUB/gate/today/sql-asm.js"; fi
# the reader links to the day's PDFs by file name (e.g. day2_textbook.pdf)
# (inside the page's JSON data, so the quotes are escaped: href=\"day2_textbook.pdf\")
stage_pdfs() {  # stage_pdfs DAYDIR DEST: copy the PDFs the reader links (none on a web-only day)
  for REL in $(grep -o 'href=\\\?"[^"/:\\]*\.pdf' "$1/reader/index.html" | sed 's/^href=\\\?"//' | sort -u || true); do
    [ -f "$1/$REL" ] || { echo "ERROR: reader links a missing PDF: $1/$REL" >&2; exit 1; }
    cp "$1/$REL" "$2/$REL"
  done
}
stage_pdfs "$GATE_TODAY" "$PUB/gate/today"

# Earlier days at /gate/week<W>/day<N>/: same files, with the manifest scope and the cache names moved off /gate/today/.
GATE_HEADERS=""
for DAYREL in $GATE_ARCHIVE; do
  SRC="$GATE_DAYS/$DAYREL"
  DEST="$PUB/gate/$DAYREL"
  W="${DAYREL%%/*}"; N="${DAYREL##*/}"; TAG="gate-w${W#week}d${N#day}-"
  [ "$SRC" != "$GATE_TODAY" ] || { echo "GATE_ARCHIVE lists today's day $DAYREL" >&2; exit 1; }
  mkdir -p "$DEST"
  for f in index.html manifest.webmanifest sw.js icon.svg icon-192.png icon-512.png icon-maskable-192.png icon-maskable-512.png; do
    [ -f "$SRC/reader/$f" ] || { echo "missing $SRC/reader/$f" >&2; exit 1; }
    cp "$SRC/reader/$f" "$DEST/$f"
  done
  if grep -q "tex-svg.js" "$SRC/reader/index.html"; then cp "$SRC/reader/tex-svg.js" "$DEST/tex-svg.js"; fi
  if grep -q "sql-asm.js" "$SRC/reader/index.html"; then cp "$SRC/reader/sql-asm.js" "$DEST/sql-asm.js"; fi
  stage_pdfs "$SRC" "$DEST"
  sed -i "s|/gate/today/|/gate/$DAYREL/|g; s|\"name\": \"GATE Today · |\"name\": \"GATE · |; s|\"short_name\": \"GATE Today\"|\"short_name\": \"GATE ${W#week}.${N#day}\"|" "$DEST/manifest.webmanifest"
  sed -i "s|'gate-today-|'$TAG|g; s|scoped to /gate/today/|scoped to /gate/$DAYREL/|" "$DEST/sw.js"
  grep -q "/gate/today/" "$DEST/manifest.webmanifest" "$DEST/sw.js" && { echo "archive $DAYREL still names /gate/today/" >&2; exit 1; }
  GATE_HEADERS="$GATE_HEADERS
    { \"source\": \"/gate/$DAYREL/sw.js\", \"headers\": [{ \"key\": \"Cache-Control\", \"value\": \"no-cache\" }] },
    { \"source\": \"/gate/$DAYREL/manifest.webmanifest\", \"headers\": [{ \"key\": \"Cache-Control\", \"value\": \"no-cache\" }, { \"key\": \"Content-Type\", \"value\": \"application/manifest+json; charset=utf-8\" }] },"
  echo "Staged GATE $DAYREL at /gate/$DAYREL/"
done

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
    { "source": "/review/gate-3/sw.js", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/review/gate-3/manifest.webmanifest", "headers": [{ "key": "Cache-Control", "value": "no-cache" }, { "key": "Content-Type", "value": "application/manifest+json; charset=utf-8" }] },
    { "source": "/review/gate-2/sw.js", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/review/gate-2/manifest.webmanifest", "headers": [{ "key": "Cache-Control", "value": "no-cache" }, { "key": "Content-Type", "value": "application/manifest+json; charset=utf-8" }] },
    { "source": "/week/review/sw.js", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/physics/thermodynamics/module-1/sw.js", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/physics/thermodynamics/module-1/manifest.webmanifest", "headers": [{ "key": "Cache-Control", "value": "no-cache" }, { "key": "Content-Type", "value": "application/manifest+json; charset=utf-8" }] },
    { "source": "/gate/today/sw.js", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/gate/today/manifest.webmanifest", "headers": [{ "key": "Cache-Control", "value": "no-cache" }, { "key": "Content-Type", "value": "application/manifest+json; charset=utf-8" }] },@GATE_HEADERS@
    { "source": "/week/review/manifest.webmanifest", "headers": [{ "key": "Cache-Control", "value": "no-cache" }, { "key": "Content-Type", "value": "application/manifest+json; charset=utf-8" }] }
  ] } }
JSON
python3 -I - "$TMP/firebase.json" "$GATE_HEADERS" <<'PY'
import json, sys
path, extra = sys.argv[1], sys.argv[2]
text = open(path).read().replace("@GATE_HEADERS@", extra)
json.loads(text)   # stop here if the headers broke the JSON
open(path, "w").write(text)
PY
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
echo "Thermodynamics M1:  https://$PROJECT.web.app/physics/thermodynamics/module-1/"
echo "Thermo Rush:        https://$PROJECT.web.app/physics/thermodynamics-1/"
echo "Nano assignment 1:  https://$PROJECT.web.app/nanoscience/assignment-1/"
echo "Miles (web app):     https://$PROJECT.web.app/miles/"
echo "Week 4 Review (app): https://$PROJECT.web.app/review/gate/"
echo "Week 3 Review (app): https://$PROJECT.web.app/review/gate-3/"
echo "Week 2 Review (app): https://$PROJECT.web.app/review/gate-2/ (and /week/review/)"
echo "GATE today (app):    https://$PROJECT.web.app/gate/today/"
for DAYREL in $GATE_ARCHIVE; do echo "GATE $DAYREL:      https://$PROJECT.web.app/gate/$DAYREL/"; done
