#!/usr/bin/env bash
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
engine="$here/.quartz"
ref=4e13764ec45f9193892f77a42f30f3bd2fbf90f1
if [[ ! -d "$engine/.git" ]]; then
  git init -q "$engine"
  git -C "$engine" remote add origin https://github.com/MathStruct/quartz.git
fi
if [[ "$(git -C "$engine" rev-parse --verify HEAD 2>/dev/null || true)" != "$ref" ]]; then
  git -C "$engine" fetch -q --depth 1 origin "$ref"
  git -C "$engine" checkout -q --detach "$ref"
fi
exec "$engine/mathstruct/site.sh" "$here" "$here/../wiki" "$@"
