#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

cd frontend
npm ci --no-audit --no-fund
REACT_APP_PREVIEW=true npm run build
exec python3 -m http.server 5173 --bind 127.0.0.1 --directory build
