#!/bin/bash
set -euo pipefail

if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "$CLAUDE_PROJECT_DIR"

# Root dependencies (Vercel API helpers, Discord scripts)
npm install

# CLI tool — primary test suite (npm test / jest) lives here
(cd cli-tool && npm install)

# API — Vercel serverless functions, own Jest suite (cd api && npm test)
(cd api && npm install)
