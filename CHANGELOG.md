# Job Portal revision · 1 January 2027

This revision starts from the three-member archive job-portal-team.zip. The database design and valid code paths were preserved.

## Model and workload

- Removed the separate Work Location box from the ERD. The revised vacancy includes the composite location attribute. Both CRDs display the same required nested object and four references. No data migration was required.
- Kept the original five strict validators and two unique business indexes. Each default _id index and both unique constraints are now inspected on the running server.
- Corrected the capacity forecast to allow repeated rounds. With 20% reach and a 25% second-round share, 30,000 applications imply 7,500 rounds. At 75,625 applications the expectation is 18,906.25 rounds, rounded to 18,906. Logical BSON estimates are 5.81 MB and 13.98 MB before indexes and storage effects.
- Retained seed 2217 and the original data values. Of 1,800 applications, 338 have interview records. There are 252 single-round and 86 two-round cases, giving 424 rounds. These are separate measures, and neither counts unique candidates.

## Verification and documentation

- Added tools/audit-seed.js to the build to compare stored records with validator rules, inspect indexes, check ordering of dates, reject draft submissions and verify round counts.
- Extended tools/negative-tests.js to cover missing and extra location fields, wrong reference and date types, fractional salary and duplicate email. Retained existing negative cases.
- Preserved all ten CRUD files and both official driver actions. Repeated the demo on a fresh instance, checked the rename and tested the precondition on Q06.
- Updated the candidate use case, message labels, report references and presentation. The bibliography now includes actual help-page titles, URLs and the access date. The six-slide talk keeps its original palette and includes runnable commands.
- Separated AI-assisted work, proposed defense roles and documented individual work. No instructor feedback or student-authored changes were inferred.

## Evidence and boundaries

The local execution log is in docs/midterm/evidence/run.txt. The capture run and the isolated samples appear in capture.txt. All counts in the reports refer to the initial load unless specifically labeled as demo results. A local standalone cannot demonstrate replica failover or application-level authorization. No load-test results or grade guarantees are asserted.

See AUDIT.md for rubric coverage and CONTRIBUTIONS.md for outstanding authorship evidence.
