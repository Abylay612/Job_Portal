# Job Portal defense workbook

Every student should rehearse all three roles independently. The assignments grade each person separately. These prompts assign practice roles only. They do not document who contributed what.

## Five-minute team presentation

Plan for 4 minutes 30 seconds, including terminal switching. Keep the PDF in presentation mode and a terminal open in the repository with a clean build and `source .env` already run.

| Slide | Speaker | Time | Spoken explanation and action |
|---|---|---|---|
| 1 | A | 0:00–0:25 | A candidate wants an open role in Astana. A recruiter needs a current shortlist. The database supports both journeys while keeping an individual application easy to find. |
| 2 | A | 0:25–1:05 | Our assumption is eight searches per visitor for 1,500 daily visitors. This makes search the first operation to optimize. The Node client reads projected cards and separately counts a detail view. The database rejects malformed writes. |
| 3 | B | 1:05–1:55 | Trace a vacancy to its company. Only the name is copied. Trace one application to its two parents, then an interview back to that application. Explain why the unique pair is useful and why a skill list may be embedded. |
| 4 | B | 1:55–2:30 | The portal submits one find command. Location and mode narrow the search, creation date and identity settle the order, and two cards come back. No second call fetches an employer. Connection setup is outside this diagram. |
| 5 | C | 2:30–3:10 | Our deterministic seed loads 2,828 documents. 338 applications produced 424 rounds because 86 had a second interview. Duplicate skills triggered error 121. All four reference checks passed. A single employer rename touched 42 postings, showing the actual cost of copying a display name. |
| 6 | C | 3:10–4:30 | Run Q01 and read the titles aloud. Run Q06 and point to matchedCount and modifiedCount. Repeat Q06 and explain why the filter now fails. Close by identifying the limitation of a standalone test for durability. |

```text
mongosh "$MONGODB_URI" --quiet --file queries/midterm/q01_search.js
mongosh "$MONGODB_URI" --quiet --file queries/midterm/q06_stage.js
mongosh "$MONGODB_URI" --quiet --file queries/midterm/q06_stage.js
```

If Q06 already returns zero on its first run, check the stage and explain prior mutations. Rebuild the dedicated local fixture before presenting. Never substitute a screenshot for the requested live execution.

## Student A · discovery and modeling

**Why MongoDB?** The dominant read filters fields on the same document that supplies every visible card field. A projected find works without an employer join. In exchange, renaming an employer requires propagation. SQL would be attractive if master consistency dominated and indexed joins met the target. No comparative speed claim follows from this small test.

**Why embed location but reference the employer?** A location has one owner and two bounded values. It is queried by its fields but has no lifecycle of its own. An employer can publish thousands of vacancies and change its name independently. Embedding its whole profile would multiply the correction work and disclose fields that search does not need.

**What is Extended Reference?** The vacancy carries the stable company identity plus the frequently displayed name. Search can read the name directly. The master remains authoritative. If the second update fails, some cards show the old name. Re-read the master before retrying, block competing renames or check versions, then verify drift. A transaction is an option for modest fan-out on a replica set.

**How would 100 times the search traffic change the model?** The estimate becomes 1.2 million searches a day, about 14 per second on average. Measure peaks and p95 first. Try the proposed status, city, createdAt, _id index. Compare keys and documents examined with records returned. If rare modes force long scans, test a mode-inclusive alternative. Cache popular result pages only with an explicit freshness window. Shard only if measured capacity and routing justify it.

**Explain the vacancy validator and Q01/Q10.** Both nested objects are closed and require their two fields. An unknown mode fails. Q01 compares a city and an allowed set and sorts by recency. Q10 excludes closed and draft through two different negatives, combines two allowed modes with OR and uses a half-open pay interval. A new status would make the exclusion approach risky.

**Live edit.** Change Q01 to show the three best-paid hybrid roles in Astana. Keep the filter in sync with the business question.

```text
db.vacancies.find({status:"open","location.city":"Astana","location.mode":"hybrid"},
  {_id:0,title:1,monthlyKzt:1}).sort({monthlyKzt:-1,_id:1}).limit(3)
```

## Student B · applications and interviews

**Why does the many-to-many link have its own collection?** Each candidate can submit many applications and each role has its own queue. The association owns the date and stage. A pair index prevents duplicates even under concurrent insert attempts. It does not establish that either endpoint exists.

**Why do 424 rounds not imply a 23.56% interview rate?** Multiple rounds can share one applicationId. Group by that ID first. The seed contains 338 distinct applications with appointments, or 18.78% of all applications. Neither figure counts unique people.

**How does $lookup work in Q02 and Q03?** The local reference is compared with the target _id. MongoDB attaches an array of matches. At most one parent matches each ID. Unwind makes the fields directly projectable. Empty arrays vanish on ordinary unwind, which can hide an orphan. The integrity pipeline checks for missing array element zero before unwinding.

**What if a list reaches 100,000 items?** The current skills validator rejects item 13. If requirements change to 100,000 certificates, introduce one document per certificate, reference candidateId and index candidateId plus award date and _id. Serve keyset pages. Keep at most a few display items in the parent only if profiling justifies refresh costs. Backfill and compare counts before removing the old field.

**How do validators work?** The strict rule applies to inserts and updated documents. Error mode rejects violations. A string date, a missing application reference or an interview lasting 181 minutes fails. A well-typed reference to a missing parent can still pass. Application preconditions and post-load verification are separate safeguards.

**Explain Q04 and Q05.** The single submission uses a reserved candidate–vacancy pair. The scheduled rounds refer to an existing application. Ordered insertMany can retain earlier inserts after a later error. Inspect the acknowledged IDs and retry only missing slots. Production scheduling also needs recruiter availability checks.

**Live edit.** Show the oldest three applications still submitted for the sample vacancy. Add this match before the lookup in Q03 and adjust ordering and limit.

```text
db.applications.find({vacancyId:ObjectId("300000000000000000000001"),
  stage:"submitted"},{candidateId:1,appliedAt:1}).sort({appliedAt:1,_id:1}).limit(3)
```

## Student C · operations and consistency

**How do you rebuild from scratch?** Verify the host and database name. On an empty server install locked dependencies, copy the example environment and run tools/build.sh through Bash. The generator runs first. The build creates validators and unique indexes, catches the expected rejection, imports companies, inserts dependents and checks both links and baseline values. Demonstrate the guarded reset only on a disposable local job_portal. Then run the demo and verify references again.

**Why use $inc?** Concurrent read-modify-write cycles can overwrite a newer total. A single increment changes the current value atomically. Duplicate business events can still double count. If an individual vacancy becomes a write bottleneck, split approximate totals into time buckets, sum them on read or refresh a periodic rollup.

**How do indexes improve performance?** Equality prefixes narrow the index range. The remaining ordered keys may avoid a blocking sort. A unique constraint also prevents duplicates. Each additional index costs space and write work. Run explain before and after candidate indexes and compare totalDocsExamined, totalKeysExamined, nReturned and the winning plan. Small datasets may favor a collection scan.

**Explain Q06 and Q08.** The old stage in Q06 acts as a precondition. After a successful transition, a second attempt returns zero matches. Q08 targets a specific old draft. A state guard alone cannot enforce that no application references the vacancy. The seed excludes drafts from applications. In a live system, coordinate publication, deletion and application creation.

**Why do valid updates sometimes produce an inconsistent system?** Strict validation enforces the structure of each document. Q09 updates a master and then multiple dependent documents. Each write can be well-formed even when old copies remain. A repair job should reconcile by ID against the latest master value. A standalone server cannot demonstrate replicated failover.

**Live edit.** Change the calendar query to show the earliest three video interviews in October. Use an exclusive end date to avoid dropping records with fractional seconds.

```text
db.interviews.find({channel:"video",startsAt:{$gte:ISODate("2026-10-01"),
  $lt:ISODate("2026-11-01")}}).sort({startsAt:1,_id:1}).limit(3)
```

## Unannounced questions for all three members

- **What changed after feedback?** No instructor feedback was supplied. The internal review corrected the ERD to match the embedded location already used by Q01. Record any instructor-directed change separately.
- **What if company names change hourly?** Prefer joining after selecting a page, or use an explicit freshness policy with versioned propagation. Compare the smaller write burden against extra lookups.
- **Is a projected query always covered?** No. Q01 needs employer name and pay, which the proposed search index does not contain. It still needs document fetches.
- **What if a job closes during submission?** Checking first and then inserting leaves a race. Coordinate writers through a conditional write on the still-open vacancy and the application insert in a transaction on a replica set. Handle conflicts by retrying and checking the new status.
- **How do we demonstrate rejection?** Run schema/reject.js. It checks code 121 and the rule uniqueItems. A duplicate application pair instead triggers index error 11000.
- **How should we prepare?** Rotate roles, pick any two query files unseen, predict the output on a fresh fixture, run them, change one condition and explain whether the access path should change.
