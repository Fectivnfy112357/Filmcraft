#!/usr/bin/env bash
# Print the absolute path of MotionHarness's bundled agent guide.
#
# The guide lives inside the runtime cache under a content hash, so the path
# changes whenever the CLI updates. Never hardcode it — resolve it here.
#
#   bash scripts/guide.sh              # print the guide root
#   bash scripts/guide.sh pro          # print the Pro guide root
#   bash scripts/guide.sh file pro/references/authoring.md   # print one file's path
set -euo pipefail

if ! command -v mh >/dev/null 2>&1; then
  echo "mh: command not found — install with: npm install -g @motionharness/cli" >&2
  exit 1
fi

# `mh skill` prints "Source: /abs/path/skills/mh-author/SKILL.md" as its first line.
source_line=$(mh skill 2>/dev/null | head -n 1)
case "$source_line" in
  Source:*) ;;
  *)
    echo "could not resolve the guide: unexpected header '$source_line'" >&2
    exit 1
    ;;
esac

guide_root=$(dirname "${source_line#Source: }")

if [ ! -d "$guide_root" ]; then
  echo "guide directory does not exist: $guide_root" >&2
  exit 1
fi

case "${1:-}" in
  "")
    printf '%s\n' "$guide_root"
    ;;
  pro)
    printf '%s\n' "$guide_root/pro"
    ;;
  file)
    target="${2:?usage: guide.sh file <relative-path>}"
    resolved="$guide_root/$target"
    if [ ! -f "$resolved" ]; then
      echo "no such guide file: $resolved" >&2
      exit 1
    fi
    printf '%s\n' "$resolved"
    ;;
  *)
    echo "usage: guide.sh [pro | file <relative-path>]" >&2
    exit 1
    ;;
esac
