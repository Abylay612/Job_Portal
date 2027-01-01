#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
set -a
source .env
set +a
node data/generate.js
mongosh "$MONGODB_URI" --quiet --file schema/create_collections.js
mongosh "$MONGODB_URI" --quiet --file schema/reject.js
mongoimport --uri "$MONGODB_URI" --db job_portal --collection companies --file data/companies.json --jsonArray --stopOnError
mongosh "$MONGODB_URI" --quiet --file data/load.js
mongosh "$MONGODB_URI" --quiet --file data/verify.js
mongosh "$MONGODB_URI" --quiet --file data/check.js
mongosh "$MONGODB_URI" --quiet --file tools/audit-seed.js
