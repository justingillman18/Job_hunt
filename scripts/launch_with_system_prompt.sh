#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
SYSTEM_PROMPT="$(cat "$ROOT/SYSTEM_PROMPT.md")"
exec claude --append-system-prompt "$SYSTEM_PROMPT" "$@"
