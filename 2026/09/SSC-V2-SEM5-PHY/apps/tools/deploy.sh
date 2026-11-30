#!/usr/bin/env bash
# Publish everything hosted at ssc-data-science-qm. Requires: firebase login --reauth
#
# A Firebase Hosting deploy REPLACES the whole site, so this script has to publish
# every page the site serves — not just the physics apps. Anything left out here
# disappears from the live site. Add new pages to repo trackers/ and they ship
# automatically.
set -e
# Resolve symlinks first, so this works when run through a link (e.g. SSC-V4/deploy.sh).
SELF="$(readlink -f "$0")"
APPS="$(cd "$(dirname "$SELF")/.." && pwd)"
if [ -d "$APPS/../../SSC-V4" ]; then
  REPO="$(cd "$APPS/../.." && pwd)"
elif [ -d "$APPS/../../../../SSC-V4" ]; then
  REPO="$(cd "$APPS/../../../.." && pwd)"
else
  REPO="$(cd "$(dirname "$SELF")/../../../../.." && pwd)"
fi
# Keep staging beside the checkout, and optionally prepare without publishing.
PREPARE_DIR=""
for ((i=1; i<=$#; i++)); do
  if [ "${!i}" = "--prepare" ]; then
    j=$((i+1)); PREPARE_DIR="${!j}"
    [ -n "$PREPARE_DIR" ] || { echo "--prepare needs a directory" >&2; exit 1; }
  fi
done
TMP="$(mktemp -d "${TMPDIR:-/tmp}/.deploy-stage.XXXXXX")"; mkdir -p "$TMP/public"
trap 'rm -rf "$TMP"' EXIT

# Stage a page that is committed but missing from the working tree.
#   stage_from_git <repo-relative path> <destination file>
# The bytes go from git straight into the deploy directory, so a project whose
# build/ has been cleaned locally still ships exactly what was committed — and
# nothing has to be written back into that project's folder to publish it.
stage_from_git() {
  mkdir -p "$(dirname "$2")"
  git -C "$REPO" show "HEAD:$1" > "$2" 2>/dev/null && [ -s "$2" ]
}

# --- SEM5 physics study apps ---
cp "$APPS/COMPUTATIONAL_PHYSICS_1234.html" "$TMP/public/COMPUTATIONAL_PHYSICS_1234.html"
[ -f "$APPS/cp3.html" ] && cp "$APPS/cp3.html" "$TMP/public/cp3.html"
cp "$APPS/QM_1.html" "$TMP/public/QM_1.html"
cp "$APPS/SOLID_STATE_1.html" "$TMP/public/SOLID_STATE_1.html"
cp "$APPS/SOLID_STATE_1234.html" "$TMP/public/SOLID_STATE_1234.html"
cp "$APPS/LATEX_1.html" "$TMP/public/LATEX_1.html"
cp "$APPS/LATEX_12_OFFLINE.html" "$TMP/public/LATEX_12_OFFLINE.html"
cp "$APPS/LATEX_1234.html" "$TMP/public/LATEX_1234.html"
cp "$APPS/LATEX_1234_OFFLINE.html" "$TMP/public/LATEX_1234_OFFLINE.html"
cp "$APPS/PYTHON_1234.html" "$TMP/public/PYTHON_1234.html"
cp "$APPS/PYTHON_1234_OFFLINE.html" "$TMP/public/PYTHON_1234_OFFLINE.html"
cp "$APPS/PYTHON_12.html" "$TMP/public/PYTHON_12.html"
cp "$APPS/PYTHON_12_OFFLINE.html" "$TMP/public/PYTHON_12_OFFLINE.html"
cp "$APPS/MATERIAL_SCIENCE_12.html" "$TMP/public/MATERIAL_SCIENCE_12.html"
cp "$APPS/MATERIAL_SCIENCE_12_OFFLINE.html" "$TMP/public/MATERIAL_SCIENCE_12_OFFLINE.html"
cp "$APPS/QM_1.html" "$TMP/public/index.html"

# --- SEM5 maths study apps (built in SSC-V2/SEM5/MATH/apps/tools/) ---
if [ -d "$APPS/../../MATH/apps" ]; then
  MATHAPPS="$(cd "$APPS/../../MATH/apps" && pwd)"
elif [ -d "$APPS/../../../11/SSC-V2-SEM5-MATH/apps" ]; then
  MATHAPPS="$(cd "$APPS/../../../11/SSC-V2-SEM5-MATH/apps" && pwd)"
else
  MATHAPPS="$APPS"
fi
cp "$MATHAPPS/CONVEX_OPTIMIZATION_1234.html" "$TMP/public/CONVEX_OPTIMIZATION_1234.html"
cp "$MATHAPPS/CONVEX_OPTIMIZATION_1234_OFFLINE.html" "$TMP/public/CONVEX_OPTIMIZATION_1234_OFFLINE.html"

# --- SSC-V4 Real Analysis study system ---
#   /math/real-analysis       the real thing, built from the validated data/ pool
#   /math/real-analysis-test  the same app on app/mock/, for trying changes out
#
# The live page is only REBUILT when --live is passed. Without it the deploy
# republishes the committed build/index.html byte for byte, so shipping an app
# change to the test page can never quietly push unvalidated content to the
if [ -d "$REPO/SSC-V4/real-analysis" ]; then
  V4="$REPO/SSC-V4/real-analysis"
elif [ -d "$REPO/real-analysis" ]; then
  V4="$REPO/real-analysis"
else
  V4="$REPO/SSC-V4"
fi
REBUILD_LIVE=0
for arg in "$@"; do [ "$arg" = "--live" ] && REBUILD_LIVE=1; done

if [ -f "$V4/build.py" ]; then
  if [ "$REBUILD_LIVE" = "1" ]; then
    echo "Rebuilding the LIVE Real Analysis page from data/ ..."
    python3 "$V4/build.py" > /dev/null
  else
    echo "Live page: republishing the committed build (pass --live to rebuild it)."
  fi
  mkdir -p "$TMP/public/math/real-analysis"
  if [ -f "$V4/build/index.html" ]; then
    cp "$V4/build/index.html" "$TMP/public/math/real-analysis/index.html"
  elif stage_from_git "${V4#$REPO/}/build/index.html" "$TMP/public/math/real-analysis/index.html"; then
    echo "Real Analysis: build/ is not in the working tree — shipping the committed page."
  else
    echo "ERROR: $V4/build/index.html is missing from the working tree AND from git." >&2
    echo "       Deploying now would delete /math/real-analysis. Aborting." >&2
    exit 1
  fi
  if [ -f "$V4/pyq.html" ]; then
    cp "$V4/pyq.html" "$TMP/public/math/real-analysis/pyq.html"
  fi
  if [ -d "$V4/diagrams" ]; then
    cp -r "$V4/diagrams" "$TMP/public/math/real-analysis/diagrams"
  fi

  # the mock build is always fresh: it exists precisely to show current code
  python3 "$V4/build.py" --mock > /dev/null
  mkdir -p "$TMP/public/math/real-analysis-test"
  cp "$V4/build/test/index.html" "$TMP/public/math/real-analysis-test/index.html"
  if [ -d "$V4/diagrams" ]; then
    cp -r "$V4/diagrams" "$TMP/public/math/real-analysis-test/diagrams"
  fi

  # /math/real-analysis-bete: the REAL content on the CURRENT code, so a code
  # change can be tried on validated data before it goes public. Always fresh,
  # never committed, and it never touches build/index.html (the public page).
  python3 "$V4/build.py" --beta > /dev/null
  mkdir -p "$TMP/public/math/real-analysis-bete"
  cp "$V4/build/beta/index.html" "$TMP/public/math/real-analysis-bete/index.html"
  if [ -d "$V4/diagrams" ]; then
    cp -r "$V4/diagrams" "$TMP/public/math/real-analysis-bete/diagrams"
  fi
else
  echo "WARNING: $V4 missing — deploying without the Real Analysis app." >&2
fi

# --- SSC-V4 Quantum Mechanics study system ---
#   /phy/quantum-mechanics       the real thing, built from the validated data/ pool
#   /phy/quantum-mechanics-test  the test app on mock data
if [ -d "$REPO/SSC-V4/quantum-mechanics" ]; then
  QM="$REPO/SSC-V4/quantum-mechanics"
elif [ -d "$REPO/quantum-mechanics" ]; then
  QM="$REPO/quantum-mechanics"
elif [ -d "$REPO/SSC-V4/quantum mechanics" ]; then
  QM="$REPO/SSC-V4/quantum mechanics"
elif [ -d "$REPO/quantum mechanics" ]; then
  QM="$REPO/quantum mechanics"
fi

if [ -n "$QM" ] && [ -f "$QM/build.py" ]; then
  if [ "$REBUILD_LIVE" = "1" ]; then
    echo "Rebuilding the LIVE Quantum Mechanics page from data/ ..."
    python3 "$QM/build.py" > /dev/null
  else
    echo "Live QM page: republishing the committed build (pass --live to rebuild it)."
  fi
  if [ ! -f "$QM/build/index.html" ]; then
    echo "ERROR: $QM/build/index.html is missing and --live was not passed." >&2
    echo "       Deploying now would delete /phy/quantum-mechanics. Aborting." >&2
    exit 1
  fi
  mkdir -p "$TMP/public/phy/quantum-mechanics"
  cp "$QM/build/index.html" "$TMP/public/phy/quantum-mechanics/index.html"
  if [ -f "$QM/pyq.html" ]; then
    cp "$QM/pyq.html" "$TMP/public/phy/quantum-mechanics/pyq.html"
  fi
  if [ -d "$QM/diagrams" ]; then
    cp -r "$QM/diagrams" "$TMP/public/phy/quantum-mechanics/diagrams"
  fi

  # The module is an offline bundle built from flow-library/study-map. Stage it
  # with both QM entry points so the catalogue never points to a missing page.
  if [ "$REBUILD_LIVE" = "1" ]; then
    echo "Rebuilding the LIVE Module 3 study map from the shared engine ..."
    (cd "$QM/study-map" && npm run build)
  fi
  STUDY_MAP="$QM/study-map/build/index.html"
  if [ ! -s "$STUDY_MAP" ] && [ -s "$QM/study-map/Quantum-Atlas-offline.html" ]; then
    STUDY_MAP="$QM/study-map/Quantum-Atlas-offline.html"
  fi
  if [ ! -s "$STUDY_MAP" ]; then
    echo "ERROR: QM study-map bundle missing. Run npm run build in $QM/study-map." >&2
    exit 1
  fi
  mkdir -p "$TMP/public/phy/quantum-mechanics/study-map/module-3"
  cp "$STUDY_MAP" "$TMP/public/phy/quantum-mechanics/study-map/module-3/index.html"
  cp "$QM/study-map/THIRD-PARTY-NOTICES.txt" "$TMP/public/phy/quantum-mechanics/study-map/module-3/THIRD-PARTY-NOTICES.txt"

  # Module 4: Schrödinger equation for 3D problems (same engine, own bundle).
  if [ "$REBUILD_LIVE" = "1" ]; then
    echo "Rebuilding the LIVE Module 4 study map from the shared engine ..."
    (cd "$QM/study-map-4" && npm run build > /dev/null)
  fi
  STUDY_MAP4="$QM/study-map-4/build/index.html"
  if [ ! -s "$STUDY_MAP4" ] && [ -s "$QM/study-map-4/Quantum-Atlas-4-offline.html" ]; then
    STUDY_MAP4="$QM/study-map-4/Quantum-Atlas-4-offline.html"
  fi
  if [ ! -s "$STUDY_MAP4" ]; then
    echo "ERROR: QM Module 4 study-map bundle missing. Run npm run build in $QM/study-map-4." >&2
    exit 1
  fi
  mkdir -p "$TMP/public/phy/quantum-mechanics/study-map/module-4"
  cp "$STUDY_MAP4" "$TMP/public/phy/quantum-mechanics/study-map/module-4/index.html"
  cp "$QM/study-map-4/THIRD-PARTY-NOTICES.txt" "$TMP/public/phy/quantum-mechanics/study-map/module-4/THIRD-PARTY-NOTICES.txt"

  python3 "$QM/build.py" --mock > /dev/null
  mkdir -p "$TMP/public/phy/quantum-mechanics-test"
  cp "$QM/build/test/index.html" "$TMP/public/phy/quantum-mechanics-test/index.html"
  if [ -d "$QM/diagrams" ]; then
    cp -r "$QM/diagrams" "$TMP/public/phy/quantum-mechanics-test/diagrams"
  fi
else
  echo "WARNING: QM missing — deploying without the Quantum Mechanics app." >&2
fi

# --- SSC-V4 Optics study system ---
#   /phy/optics       the real thing, built from data/ (committed build/index.html)
#   /phy/optics-test  the test app on mock data
OPT="$REPO/SSC-V4/optics"
if [ -d "$OPT" ] && [ -f "$OPT/build.py" ]; then
  if [ "$REBUILD_LIVE" = "1" ]; then
    echo "Rebuilding the LIVE Optics page from data/ ..."
    python3 "$OPT/build.py" > /dev/null
  else
    echo "Live Optics page: republishing the committed build (pass --live to rebuild it)."
  fi
  if [ ! -f "$OPT/build/index.html" ]; then
    echo "ERROR: $OPT/build/index.html is missing and --live was not passed." >&2
    echo "       Deploying now would delete /phy/optics. Aborting." >&2
    exit 1
  fi
  mkdir -p "$TMP/public/phy/optics"
  cp "$OPT/build/index.html" "$TMP/public/phy/optics/index.html"
  if [ -d "$OPT/diagrams" ]; then
    cp -r "$OPT/diagrams" "$TMP/public/phy/optics/diagrams"
  fi

  python3 "$OPT/build.py" --mock > /dev/null
  mkdir -p "$TMP/public/phy/optics-test"
  cp "$OPT/build/test/index.html" "$TMP/public/phy/optics-test/index.html"
  if [ -d "$OPT/diagrams" ]; then
    cp -r "$OPT/diagrams" "$TMP/public/phy/optics-test/diagrams"
  fi
else
  echo "WARNING: Optics missing — deploying without the Optics app." >&2
fi

# --- SSC-V4 Probability: Ross Ch. 1 (Module 1) stellar map, offline bundle ---
PROB_MAP="$REPO/SSC-V4/probability/study-map"
if [ -d "$PROB_MAP" ]; then
  if [ "$REBUILD_LIVE" = "1" ]; then
    echo "Rebuilding the LIVE Probability Module 1 study map from the shared engine ..."
    (cd "$PROB_MAP" && npm run build > /dev/null)
  fi
  STUDY_MAP_PROB1="$PROB_MAP/build/index.html"
  if [ ! -s "$STUDY_MAP_PROB1" ] && [ -s "$PROB_MAP/Probability-Atlas-offline.html" ]; then
    STUDY_MAP_PROB1="$PROB_MAP/Probability-Atlas-offline.html"
  fi
  if [ ! -s "$STUDY_MAP_PROB1" ]; then
    echo "ERROR: Probability study-map bundle missing. Run npm run build in $PROB_MAP." >&2
    exit 1
  fi
  mkdir -p "$TMP/public/math/probability/study-map/module-1"
  cp "$STUDY_MAP_PROB1" "$TMP/public/math/probability/study-map/module-1/index.html"
fi

# --- SSC-V4 Probability: Ross Ch. 2 (Module 2) stellar map, offline bundle ---
PROB_MAP2="$REPO/SSC-V4/probability/study-map-2"
if [ -d "$PROB_MAP2" ]; then
  if [ "$REBUILD_LIVE" = "1" ]; then
    echo "Rebuilding the LIVE Probability Module 2 study map from the shared engine ..."
    (cd "$PROB_MAP2" && npm run build > /dev/null)
  fi
  STUDY_MAP_PROB2="$PROB_MAP2/build/index.html"
  if [ ! -s "$STUDY_MAP_PROB2" ] && [ -s "$PROB_MAP2/Probability-Atlas-2-offline.html" ]; then
    STUDY_MAP_PROB2="$PROB_MAP2/Probability-Atlas-2-offline.html"
  fi
  if [ ! -s "$STUDY_MAP_PROB2" ]; then
    echo "ERROR: Probability Module 2 study-map bundle missing. Run npm run build in $PROB_MAP2." >&2
    exit 1
  fi
  mkdir -p "$TMP/public/math/probability/study-map/module-2"
  cp "$STUDY_MAP_PROB2" "$TMP/public/math/probability/study-map/module-2/index.html"
fi

# --- SSC-V4 Probability: chapter checkpoints on shared flow-library ---
PROB="$REPO/SSC-V4/probability"
if [ -d "$PROB" ] && [ -f "$PROB/build.py" ]; then
  if [ "$REBUILD_LIVE" = "1" ]; then
    node "$PROB/tools/audit.js"
    node "$PROB/tools/check_tex.js"
    node "$PROB/tools/audit_ross.js" --strict
    python3 "$PROB/tools/coverage.py"
    python3 "$PROB/build.py" > /dev/null
  fi
  if [ ! -s "$PROB/build/index.html" ]; then
    echo "ERROR: Probability live build missing; refusing to remove its hosted route." >&2
    exit 1
  fi
  mkdir -p "$TMP/public/math/probability" "$TMP/public/math/probability-test"
  if [ -d "$PROB/diagrams" ]; then
    cp -r "$PROB/diagrams" "$TMP/public/math/probability/diagrams"
    cp -r "$PROB/diagrams" "$TMP/public/math/probability-test/diagrams"
  fi
  cp "$PROB/build/index.html" "$TMP/public/math/probability/index.html"
  if [ -f "$PROB/build/source-guide.html" ]; then
    cp "$PROB/build/source-guide.html" "$TMP/public/math/probability/source-guide.html"
  fi
  python3 "$PROB/build.py" --mock > /dev/null
  cp "$PROB/build/test/index.html" "$TMP/public/math/probability-test/index.html"
  if [ -f "$PROB/build/source-guide.html" ]; then
    cp "$PROB/build/source-guide.html" "$TMP/public/math/probability-test/source-guide.html"
  fi
fi

# --- SSLC bilingual study app (Kerala SCERT, Class 8-10) ---
#   /pre/<subject>-test   one page per subject, built from app/mock/
#   /pre/<subject>        the same page on the validated data/ pool, published
#                         only once build/<subject>/index.html has been committed
#
# Subject ids inside the app are phy/che/bio/mat; the URL uses the full word.
if [ -d "$REPO/SSLC/app" ] && [ -f "$REPO/SSLC/build.py" ]; then
  SSLC="$REPO/SSLC"
  for pair in "phy physics" "che chemistry" "bio biology" "mat maths"; do
    set -- $pair; SID="$1"; SNAME="$2"

    # the mock page is always rebuilt: it exists to show the current code
    python3 "$SSLC/build.py" --mock --subject "$SID" > /dev/null
    mkdir -p "$TMP/public/pre/$SNAME-test"
    cp "$SSLC/build/test/$SID/index.html" "$TMP/public/pre/$SNAME-test/index.html"
    if [ -d "$SSLC/diagrams" ]; then
      cp -rL "$SSLC/diagrams" "$TMP/public/pre/$SNAME-test/diagrams"
    fi

    # the live page follows the same rule as the other apps: rebuilt only with
    # --live, and never silently dropped if the committed build is missing
    if [ "$REBUILD_LIVE" = "1" ] && [ -d "$SSLC/data" ]; then
      echo "Rebuilding the LIVE SSLC $SNAME page from data/ ..."
      python3 "$SSLC/build.py" --subject "$SID" > /dev/null
    fi
    if [ -f "$SSLC/build/$SID/index.html" ]; then
      mkdir -p "$TMP/public/pre/$SNAME"
      cp "$SSLC/build/$SID/index.html" "$TMP/public/pre/$SNAME/index.html"
      if [ -d "$SSLC/diagrams" ]; then
        cp -rL "$SSLC/diagrams" "$TMP/public/pre/$SNAME/diagrams"
      fi
    fi
  done

  # Math Base (Class 8 Mathematics & Foundations)
  mkdir -p "$TMP/public/pre/math-base-test" "$TMP/public/pre/math-test"
  if [ -f "$SSLC/build/test/index.html" ]; then
    cp "$SSLC/build/test/index.html" "$TMP/public/pre/math-base-test/index.html"
    cp "$SSLC/build/test/index.html" "$TMP/public/pre/math-test/index.html"
  fi
  if [ -d "$SSLC/diagrams" ]; then
    cp -rL "$SSLC/diagrams" "$TMP/public/pre/math-base-test/diagrams"
    cp -rL "$SSLC/diagrams" "$TMP/public/pre/math-test/diagrams"
  fi

  if [ "$REBUILD_LIVE" = "1" ] && [ -d "$SSLC/data" ]; then
    echo "Rebuilding the LIVE Math Base page from data/ ..."
    python3 "$SSLC/build.py" > /dev/null
  fi
  if [ -f "$SSLC/build/index.html" ]; then
    mkdir -p "$TMP/public/pre/math-base" "$TMP/public/pre/math" "$TMP/public/math"
    cp "$SSLC/build/index.html" "$TMP/public/pre/math-base/index.html"
    cp "$SSLC/build/index.html" "$TMP/public/pre/math/index.html"
    cp "$SSLC/build/index.html" "$TMP/public/math/index.html"
    if [ -d "$SSLC/diagrams" ]; then
      cp -rL "$SSLC/diagrams" "$TMP/public/pre/math-base/diagrams"
      cp -rL "$SSLC/diagrams" "$TMP/public/pre/math/diagrams"
      cp -rL "$SSLC/diagrams" "$TMP/public/math/diagrams"
    fi
  fi
else
  echo "WARNING: $REPO/SSLC missing — deploying without the SSLC apps." >&2
fi

# --- SSC-V6 study days (every page of each study-day-* folder) ---
#   /ssc-v6/<study-day folder>/<same relative path as in the repo>
# Only the pages and what they load (manifest, icons, sw.js) are shipped. Build
# inputs (source/, verification/, src/, data/, node_modules/) stay out of the site.
V6="$REPO/SSC-V6"
if [ ! -d "$V6" ] && [ -d "$REPO/../10/SSC-V6" ]; then
  V6="$(cd "$REPO/../10/SSC-V6" && pwd)"
fi
if [ -d "$V6" ]; then
  for DAY in "$V6"/study-day-*/; do
    DAY="${DAY%/}"; NAME="$(basename "$DAY")"
    while IFS= read -r REL; do
      mkdir -p "$TMP/public/ssc-v6/$NAME/$(dirname "$REL")"
      cp "$DAY/$REL" "$TMP/public/ssc-v6/$NAME/$REL"
    done < <(cd "$DAY" && find . -type f \( -name '*.html' -o -name '*.webmanifest' -o -name 'sw.js' -o -name 'icon-*.png' \) \
      -not -path '*/node_modules/*' -not -path '*/source/*' -not -path '*/verification/*' \
      -not -path '*/src/*' -not -path '*/data/*' -not -path '*/.*' | sed 's|^\./||')
  done
else
  echo "WARNING: $V6 missing — deploying without the SSC-V6 study days." >&2
fi

# --- Study plan v5 (SSC-V6/study-plan-v5.html) and its install files ---
#   /study-plan-v5/                  the study plan (index.html)
#   Study match pages are no longer published (removed from the deploy).
#   (resource PDFs stay on GitHub; the Resources tab links there)
#   install as app: manifest.webmanifest, sw.js and icons at /study-plan-v5/
# The study plan opens these paths relative to its own page, so the tree is copied as it is in the repo.
PLAN_DIR="$V6/study-plan-v5.html"
if [ -f "$PLAN_DIR" ]; then
  mkdir -p "$TMP/public/study-plan-v5"
  cp "$PLAN_DIR" "$TMP/public/study-plan-v5/index.html"
  # resource PDFs are not hosted: the Resources tab links to the GitHub branch
  # install as app: manifest, service worker and icons sit beside the page (the page registers sw.js)
  APP="$V6/study-plan-app"
  for F in icon.svg icon-192.png icon-512.png manifest.webmanifest sw.js; do
    if [ ! -f "$APP/$F" ]; then echo "ERROR: $APP/$F missing; the study plan cannot be installed." >&2; exit 1; fi
    cp "$APP/$F" "$TMP/public/study-plan-v5/$F"
  done
else
  echo "WARNING: $PLAN_DIR missing — deploying without the study plan." >&2
fi

# --- Study plan v6 (STUDY-PLAN-V6/src/study-plan-v6.html) and its install files ---
#   /study-plan-v6/                  the semester 6 study plan (index.html)
#   /study-plan/                     default alias pointing to latest study plan
PLAN6="$REPO/../11/STUDY-PLAN-V6/src/study-plan-v6.html"
if [ ! -f "$PLAN6" ] && [ -f "$REPO/../../2026/11/STUDY-PLAN-V6/src/study-plan-v6.html" ]; then
  PLAN6="$REPO/../../2026/11/STUDY-PLAN-V6/src/study-plan-v6.html"
fi
if [ -f "$PLAN6" ]; then
  mkdir -p "$TMP/public/study-plan-v6" "$TMP/public/study-plan"
  cp "$PLAN6" "$TMP/public/study-plan-v6/index.html"
  cp "$PLAN6" "$TMP/public/study-plan/index.html"
  APP6="$(dirname "$PLAN6")/app"
  for F in icon.svg icon-192.png icon-512.png manifest.webmanifest sw.js; do
    if [ -f "$APP6/$F" ]; then
      cp "$APP6/$F" "$TMP/public/study-plan-v6/$F"
      cp "$APP6/$F" "$TMP/public/study-plan/$F"
    fi
  done
fi

# --- Study plan GATE (STUDY-PLAN-GATE-V1/src/study-plan-gate.html) and its install files ---
#   /study-plan-gate/               the GATE Data Science & AI study plan (index.html)
#   /study-paln-gate/               typo alias
PLANGATE="$REPO/../11/STUDY-PLAN-GATE-V1/src/study-plan-gate.html"
if [ ! -f "$PLANGATE" ] && [ -f "$REPO/../../2026/11/STUDY-PLAN-GATE-V1/src/study-plan-gate.html" ]; then
  PLANGATE="$REPO/../../2026/11/STUDY-PLAN-GATE-V1/src/study-plan-gate.html"
fi
if [ -f "$PLANGATE" ]; then
  mkdir -p "$TMP/public/study-plan-gate" "$TMP/public/study-paln-gate"
  cp "$PLANGATE" "$TMP/public/study-plan-gate/index.html"
  cp "$PLANGATE" "$TMP/public/study-paln-gate/index.html"
  APPGATE="$(dirname "$PLANGATE")/app"
  for F in icon.svg icon-192.png icon-512.png manifest.webmanifest sw.js; do
    if [ -f "$APPGATE/$F" ]; then
      cp "$APPGATE/$F" "$TMP/public/study-plan-gate/$F"
      cp "$APPGATE/$F" "$TMP/public/study-paln-gate/$F"
    fi
  done
fi

# --- SSC-V6 revision cards (SSC-V6/revision/<subject>/<module>/index.html) ---
#   /revision/optics/1/ … built by SSC-V6/revision/src/build.py (src/ stays out of the site)
if [ -d "$V6/revision" ]; then
  while IFS= read -r REL; do
    mkdir -p "$TMP/public/revision/$(dirname "$REL")"
    cp "$V6/revision/$REL" "$TMP/public/revision/$REL"
  done < <(cd "$V6/revision" && find . -type f -name '*.html' -not -path './src/*' | sed 's|^\./||')
fi

# --- Study plan GATE V2 (STUDY-PLAN-GATE-V2/study-plan-gate-v2.html, one offline file) ---
#   /study-plan-gate-v2/   the V2 plan; sits beside V1 in the same year/month folder
PLANGATE2="$(dirname "$PLANGATE")/../../STUDY-PLAN-GATE-V2/study-plan-gate-v2.html"
if [ -f "$PLANGATE2" ]; then
  mkdir -p "$TMP/public/study-plan-gate-v2"
  cp "$PLANGATE2" "$TMP/public/study-plan-gate-v2/index.html"
else
  echo "WARNING: $PLANGATE2 missing — deploying without the GATE V2 plan." >&2
fi

# --- exam trackers and checklists (repo trackers/) ---
if compgen -G "$REPO/trackers/*.html" > /dev/null; then
  cp "$REPO"/trackers/*.html "$TMP/public/"
else
  echo "WARNING: no pages found in $REPO/trackers — deploying without them would" >&2
  echo "         remove every tracker from the live site. Aborting." >&2
  exit 1
fi

cat > "$TMP/firebase.json" <<'JSON'
{ "hosting": { "site": "ssc-data-science-qm", "public": "public",
  "ignore": ["firebase.json", "**/.*"],
  "headers": [
    { "source": "**/*.html", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/pre/**", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/math/**", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] },
    { "source": "/phy/**", "headers": [{ "key": "Cache-Control", "value": "no-cache" }] }
  ] } }
JSON
echo '{ "projects": { "default": "data-science-ef878" } }' > "$TMP/.firebaserc"

if [ -n "$PREPARE_DIR" ]; then
  mkdir -p "$PREPARE_DIR"
  cp -r "$TMP/." "$PREPARE_DIR/"
  echo "Prepared hosting files in $PREPARE_DIR (no deployment)."
  exit 0
fi

echo "Publishing $(ls "$TMP/public" | wc -l) files..."
cd "$TMP"
firebase deploy --only hosting:ssc-data-science-qm --project data-science-ef878

BASE="https://ssc-data-science-qm.web.app"
echo ""
echo "Physics apps:"
for f in COMPUTATIONAL_PHYSICS_1234 cp3 QM_1 SOLID_STATE_1 SOLID_STATE_1234 LATEX_1 LATEX_12_OFFLINE LATEX_1234 LATEX_1234_OFFLINE PYTHON_1234 PYTHON_1234_OFFLINE PYTHON_12 PYTHON_12_OFFLINE \
         MATERIAL_SCIENCE_12 MATERIAL_SCIENCE_12_OFFLINE; do
  echo "  → $BASE/$f.html"
done
echo ""
echo "Maths apps:"
for f in CONVEX_OPTIMIZATION_1234 CONVEX_OPTIMIZATION_1234_OFFLINE; do
  echo "  → $BASE/$f.html"
done
echo ""
echo "Real Analysis study system:"
echo "  → $BASE/math/real-analysis        (validated data)"
echo "  → $BASE/math/real-analysis-test   (mock data — safe to break)"
echo "  → $BASE/math/real-analysis-bete   (real data on the newest code — preview)"
echo ""
echo "Quantum Mechanics study system:"
echo "  → $BASE/phy/quantum-mechanics       (validated data)"
echo "  → $BASE/phy/quantum-mechanics-test  (mock data — safe to break)"
echo "  → $BASE/phy/quantum-mechanics/study-map/module-3/  (offline study map)"
echo "  → $BASE/phy/quantum-mechanics/study-map/module-4/  (offline study map)"
echo ""
echo "Optics study system:"
echo "  → $BASE/phy/optics       (validated data)"
echo "  → $BASE/phy/optics-test  (mock data — safe to break)"
echo ""
echo "Probability: $BASE/math/probability (Ross · GATE DA)"
echo "  → $BASE/math/probability/study-map/module-1/  (Ross Ch. 1 stellar map)"
echo "  → $BASE/math/probability/study-map/module-2/  (Ross Ch. 2 stellar map)"
echo ""
echo "SSLC study apps (Kerala SCERT, EN + മലയാളം):"
for pair in physics chemistry biology maths; do
  echo "  → $BASE/pre/$pair-test   (mock data — safe to break)"
done
echo "  → $BASE/pre/math             (Class 8 Mathematics & Foundation - Live)"
echo "  → $BASE/math                 (Class 8 Mathematics & Foundation - Live)"
echo "  → $BASE/pre/math-base        (Class 8 Mathematics & Foundation)"
echo "  → $BASE/pre/math-base-test   (mock data — safe to break)"
echo ""
echo "Study plan GATE V2 (GATE DA 2027, 2 h/day):"
echo "  → $BASE/study-plan-gate-v2/"
echo ""
echo "Trackers & checklists:"
for f in "$REPO"/trackers/*.html; do
  echo "  → $BASE/$(basename "$f")"
done
echo ""
echo "Study plan v6 (Semester 6):"
echo "  → $BASE/study-plan-v6/"
echo "  → $BASE/study-plan/"
echo ""
echo "Study plan v5 (with study match, practice and resources):"
echo "  → $BASE/study-plan-v5/"
echo ""
echo "SSC-V6 study days:"
(cd "$TMP/public/ssc-v6" 2>/dev/null && find . -name '*.html' | sed 's|^\./|  → '"$BASE"'/ssc-v6/|' | sort) || true
