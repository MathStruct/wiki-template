#!/usr/bin/env bash
# Build this wiki with icosahedrite, the engine of the MathStruct sites
# (https://github.com/MathStruct/Icosahedrite). Needs git and Node >= 22.18.
#
#   site/build.sh            # -> site/public/
#   site/build.sh --serve    # live preview on http://localhost:8080, rebuilt as you edit
#
# The engine is fetched into site/.quartz/ (gitignored) at the commit below. ICOSAHEDRITE_REF
# names another one; ICOSAHEDRITE_DIR, a checkout of your own.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
ref="${ICOSAHEDRITE_REF:-2076693e689d1b73e1601b37c48eb8eb9e9d98fc}"
engine="${ICOSAHEDRITE_DIR:-$here/.quartz}"
if [[ -z "${ICOSAHEDRITE_DIR:-}" ]]; then
  if [[ ! -d "$engine/.git" ]]; then
    git init -q "$engine"
    git -C "$engine" remote add origin https://github.com/MathStruct/Icosahedrite.git
  fi
  if [[ "$(git -C "$engine" rev-parse --verify HEAD 2>/dev/null || true)" != "$ref" ]]; then
    git -C "$engine" fetch -q --depth 1 origin "$ref"
    git -C "$engine" checkout -q -f --detach FETCH_HEAD
  fi
fi
exec "$engine/mathstruct/site.sh" "$here" "$here/../wiki" "$@"
