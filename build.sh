#!/usr/bin/env bash
# build.sh — rebuild the index and stage it into web/ for local preview.
#
# CI does this automatically on push (see .github/workflows/deploy-pages.yml),
# but you might want to do it locally to test the web UI before deploying.
#
#   ./build.sh             # rebuild and stage
#   ./build.sh --serve     # rebuild, stage, and start a local server on :8000

set -euo pipefail
cd "$(dirname "$0")"

python3 cli.py ingest
cp librarian.db web/librarian.db
echo "[build] web/librarian.db ready ($(ls -lh web/librarian.db | awk '{print $5}'))"

if [[ "${1:-}" == "--serve" ]]; then
  echo "[build] serving web/ at http://localhost:8000 — Ctrl+C to stop"
  cd web && python3 -m http.server 8000
fi
