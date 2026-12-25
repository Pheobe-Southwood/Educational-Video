#!/usr/bin/env bash
set -euo pipefail

# One-command build for this episode from anywhere inside the monorepo
EP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${EP_DIR}/../../../.." && pwd)"

cd "${REPO_ROOT}"
python3 -u -m shared.pipeline all "${EP_DIR}" --quality "${1:-high}" --workers "${2:-4}"
