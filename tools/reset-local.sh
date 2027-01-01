#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
source .env
if [[ "$MONGODB_URI" != "mongodb://127.0.0.1:27017/job_portal" || "${1:-}" != "DROP_LOCAL_JOB_PORTAL" ]]; then
  echo 'Refusing reset. Use only with the default local URI and explicit drop argument.' >&2
  exit 1
fi
mongosh "$MONGODB_URI" --quiet --eval 'if(db.getName()!=="job_portal") throw Error("Wrong DB"); printjson(db.dropDatabase())'
bash tools/build.sh
