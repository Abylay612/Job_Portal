#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .env
for f in queries/midterm/q*.js; do
  echo "$f"
  mongosh "$MONGODB_URI" --quiet --file "$f"
done
npm start
mongosh "$MONGODB_URI" --quiet --file data/verify.js
