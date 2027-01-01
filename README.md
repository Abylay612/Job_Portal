# Job Portal · Topic 11

Advanced Databases (NoSQL), RBDNoSQL 2217. Five collections support job search, applications, recruiter review and scheduling. This repository contains a database prototype and CLI demonstration. No web server is needed.

## Team

| Team member | Group | GitHub |
|---|---|---|
| Askarova Zeinep | SE-2534 | [zeynepaskar](https://github.com/zeynepaskar) |
| Abylay Opayev | SE-2534 | [devsome187](https://github.com/devsome187) |
| Abylay Maksutov | SE-2508 | [Abylay612](https://github.com/Abylay612) |

## 1. Prerequisites

Use a dedicated local MongoDB Community Server 8.0.x or newer instance. Tested with server 8.0.12, mongosh 2.5.6, MongoDB Database Tools 100.12.2 (mongoimport), Node.js 24.24.0, npm 11.21.3 and the official mongodb 6.21.0 driver. Use Bash 5.x on Linux or WSL. The lockfile pins npm dependencies. No Python or browser is needed to rebuild the database.

From the extracted job-portal directory, check the tools on PATH.

```text
mongod --version
mongosh --version
mongoimport --version
node --version
npm --version
bash --version
```

If no server is running, start one in a separate terminal. Keep the terminal open. Use a new, dedicated directory outside the repository.

```text
mkdir -p "$HOME/job-portal-db"
mongod --dbpath "$HOME/job-portal-db" --bind_ip 127.0.0.1 --port 27017
```

## 2. Build once on an empty database

Run from the project root. The example points to a local, unauthenticated teaching instance. Only source a trusted local .env. Keep the database name job_portal in the URI. Never commit a private .env or paste credentials into a report.

```text
npm ci --no-fund --no-audit
cp .env.example .env
source .env
mongosh "$MONGODB_URI" --quiet --eval 'print(db.getName(), db.version())'
bash tools/build.sh
```

The build refuses to create collections in a nonempty job_portal. The following is the expanded equivalent. Use it **instead of** the last command if demonstrating each phase.

```text
source .env
node data/generate.js
mongosh "$MONGODB_URI" --quiet --file schema/create_collections.js
mongosh "$MONGODB_URI" --quiet --file schema/reject.js
mongoimport --uri "$MONGODB_URI" --db job_portal --collection companies --file data/companies.json --jsonArray --stopOnError
mongosh "$MONGODB_URI" --quiet --file data/load.js
mongosh "$MONGODB_URI" --quiet --file data/verify.js
mongosh "$MONGODB_URI" --quiet --file data/check.js
mongosh "$MONGODB_URI" --quiet --file tools/audit-seed.js
```

Error 121 for duplicate skills is intentional and caught. The build imports 24 companies and calls insertMany for 400 candidates, 180 vacancies, 1,800 applications and 424 interviews. Generator seed 2217 fixes identifiers, dates and distributions. The verification script checks four parent paths and copied names. The baseline check compares every loaded document against the generated Extended JSON in ID order, ignoring object field order. Do not run the baseline comparison after mutations.

### Baseline checks and modeling assumptions

The ERD has five entities. In the CRD, vacancies.location is the required object {city, mode}. It has no collection or reference. The baseline audit checks every stored record against the installed validators, all five _id indexes, the two business indexes and the chronology of submissions and interviews. Search and calendar indexes remain proposals for the Endterm.

The capacity scenario estimates 20% interview reach and 1.25 rounds per qualifying application. This implies 25 appointments per 100 applications. Seed 2217 instead produces 338 distinct participating applications out of 1,800 (18.78%) and 424 appointments (23.56 per 100). Of the 338, 252 have one round and 86 have two. These figures describe the initial dataset. Q05 adds two follow-ups to an existing case. The generator favors matched profiles and older postings have terminal outcomes. Neither the ratios nor dates are labor-market measurements.

Optional rejection tests on a disposable fresh database check eleven invalid updates plus duplicate candidate email and candidate–vacancy pairs.

```text
source .env
mongosh "$MONGODB_URI" --quiet --file tools/negative-tests.js
```

## 3. Run the ten files and driver

```text
bash tools/demo.sh
```

The following commands expand the demo script. Choose either method and run it once per clean build.

```text
source .env
for file in queries/midterm/q*.js; do
  mongosh "$MONGODB_URI" --quiet --file "$file" || break
done
npm start
mongosh "$MONGODB_URI" --quiet --file data/verify.js
```

Each file uses a known fixture and does not require an earlier query to create its inputs. Q04 and Q05 use fixed IDs, so repeated inserts fail with a duplicate key. Q06 and Q08 no longer match after their first success. Q07 and the driver increment the counter on every run. Q09 refreshes all copies and changes subsequent search results. After the full run expect 179 vacancies, 1,801 applications and 426 interviews. Counts for companies and candidates are unchanged.

## 4. Rehearse the defense

Only on a disposable local teaching database, the following command **deletes the entire local job_portal database** and recreates it. It refuses any URI other than the local example. This is optional for the first build. Inspect tools/reset-local.sh before use.

```text
bash tools/reset-local.sh DROP_LOCAL_JOB_PORTAL
source .env
mongosh "$MONGODB_URI" --quiet --file queries/midterm/q01_search.js
mongosh "$MONGODB_URI" --quiet --file queries/midterm/q06_stage.js
mongosh "$MONGODB_URI" --quiet --file queries/midterm/q06_stage.js
```

Expect two cards, then one modified record, then zero matches. Reset before a new full demonstration. On failure check the URI suffix and PATH. If the import was interrupted, inspect the error first, then reset only a disposable database. A numeric validation failure calls for checking the integer type. Dates and references must be parsed with EJSON.parse or mongoimport.

## 5. Project map

- **docs/a3** contains the report, ERD and CRD. data/samples contains one linked document per collection.
- **docs/midterm** contains the report, final CRD, UML diagrams, six slides, live console captures and execution log.
- **schema** contains the strict validators, two unique indexes and rejection test. data contains the generator, loaders and verification.
- **queries/midterm** contains ten independent mongosh files. app/index.js repeats Q01 and Q07 through the Node.js driver.
- **CHANGELOG.md** records the revision. CONTRIBUTIONS.md separates recorded work from proposed review tasks. DEFENSE.md covers timing, individual questions and live edits. AUDIT.md maps the grading criteria and outstanding actions.

The reports and slides include editable HTML. The optional guide builder tools/guide.py also requires Pandoc and Beautiful Soup 4 (beautifulsoup4). Retain adjacent SVG and evidence files, edit the HTML, then print in Chromium with CSS page size, background graphics on and browser headers off. For source regeneration edit tools/reports.py first, since running it overwrites report HTML and PDFs. Optional tools/diagrams.py regenerates SVG files. Document generation and tools/evidence.py use Python 3.12 with Playwright and Chromium (set CHROMIUM to its executable). For new captures, start on a fresh database and run `source .env && export MONGODB_URI && python tools/evidence.py` instead of the ordinary query loop. The console serializes live results to compact JSON. Do not present someone else's run as your own.

## 6. GitHub handoff

Use a private team repository. Confirm the mixed-group filename convention and record student revisions, review git status, then publish to your own empty GitHub repository. Do not upload node_modules, .env or database files. Grant the instructor read access and check the link before uploading both required PDFs and the repository link to the LMS at their respective deadlines.


The [print edition of this README](docs/README.pdf) and the [defense workbook](docs/Defense_and_Audit.pdf) use the shared print stylesheet. The browser edition is available in [docs/README.html](docs/README.html). The ten grayscale figures retain the dimensions of the original console captures. The unchanged originals are in [Original_Captures.zip](docs/midterm/evidence/Original_Captures.zip).
