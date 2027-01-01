# Rubric and consistency audit

The two supplied course briefs govern submission. Point values below are rubric weights. No grade, authorship, instructor approval or performance target is certified.

## Assignment 3

| Criterion | Points | Evidence and remaining action |
|---|---:|---|
| Evaluate the application workload | 20 | Page 1 contains four scenario sentences, five volume estimates with BSON means, annual growth and 12 ranked operations. Validate the planning assumptions with the team. |
| Map entities and relationships | 25 | Pages 2–3 show two separate diagrams, multiplicities, relationship sizes and decisions based on joint reads, independent queries and independent changes. |
| Finalize each collection | 15 | Pages 4–6 list nested fields, ranges, required types, Extended JSON samples, index choices and growth limits. All three ranked reads also ran against only the five sample documents. |
| Apply design patterns | 10 | Pages 7–8 compare complete examples for Extended Reference and Computed. The former trades search joins for rename maintenance. The latter sacrifices event history. |
| Evaluate the model | 15 | Pages 9–10 use actual Q01–Q03, compare SQL with the chosen mixed approach and close with AI usage. Student revisions remain required. |
| Individual defense | 15 | Practice the changed assumptions in DEFENSE.md. Every member must defend independently in Week 4. |

The PDF contains a title plus ten content pages. Confirm Topic 11 in the LMS, the two-team limit for the group and the Week 4 deadline. The title lists all three members. The filename uses the first listed member and group.

## Midterm

| Criterion | Points | Evidence and remaining action |
|---|---:|---|
| Project framing and UML | 10 | Pages 1–2 compare LinkedIn Jobs and Indeed from public workflows and include both UML diagrams. The sequence covers Q01 only. |
| Schema design and validation | 25 | Pages 3–4 present final CRD, change status, strict schema definitions and the rejected insert. No instructor comments were supplied. Reconcile any actual feedback. |
| Data population and import | 15 | Page 5 covers 2,828 synthetic records. The two largest collections contain 1,800 and 424 documents. The scripts exercise both import methods and four parent checks. |
| CRUD operations and driver | 20 | Pages 6–10 show ten questions, code and captured output. Page 11 covers the driver, tested environment and AI usage. |
| Repository, report and presentation | 5 | README and scripts cover rebuild. The PDF has a title plus eleven content pages. Six slides have a 4:30 rehearsal plan. Actual timing, access and upload remain open. |
| Individual defense | 25 | Practice the reset, validator walkthrough, two randomly selected queries and one live modification per person. Attendance and answers remain individual. |

Use the prescribed Midterm_LastName1_LastName2_Group.pdf naming rule. The brief shows only two surnames for teams of up to three. Ask the instructor whether to append the third surname. Include all three on the title page regardless. Upload before the Week 5 defense slot.

## Query coverage

| File | Workload | Main evidence |
|---|---:|---|
| Q01 | 1 | Embedded city and mode, $in, projection, sort and limit |
| Q02 | 2 | Candidate history with $lookup and $unwind |
| Q03 | 3 | Recruiter queue, $nor, candidate reference |
| Q04 | 4 | insertOne with unique pair |
| Q05 | 6 | insertMany of two interview rounds |
| Q06 | 5 | Guarded $set |
| Q07 | 7 | $inc with Int32 |
| Q08 | 10 | deleteOne with cutoff and state guard |
| Q09 | 11 | One business operation with two writes to refresh copied names |
| Q10 | 8 | $gt, $lte, $ne, $and, $or and $not |

Operations 9 and 12 model publishing and inspecting engagement. The ten required demonstration files cover ten distinct operations. Publication is represented in the fixture. Assignment 3 includes a view-total read. The implemented CLI is limited to the two required driver operations.

## Test record and limitations

- **The local server** used MongoDB Community 8.0.12 on a standalone instance with Unix sockets disabled. A test-only copy redirected the missing Linux CPU topology file to a local file reporting CPUs 0–8. Server binaries and environment files are excluded from the ZIP. Test the ordinary installed server on the defense machine.
- **The clean load** used mongoimport and insertMany. Each collection matched its JSON fixture before and after the guarded drop and rebuild. All four orphan counts were zero and copied company names matched after Q09. See docs/midterm/evidence/run.txt. The final isolated sample test in capture.txt replaced the disposable records with one document per collection solely to check Q01–Q03.
- **The rejection script** caught 121 for repeated skills. Additional checks rejected eleven malformed updates and two duplicate keys. Q06 changed one record and then matched zero on replay. See docs/midterm/evidence/run.txt and tools/negative-tests.js.
- **The ten PNGs** and capture.txt record the live output console from tools/evidence.py in a separate fresh run. They display compact JSON. The raw log preserves shell output. If the instructor requires a native terminal screenshot, repeat the commands in the preferred interface.
- **Search timings** are assumptions. No load test, Atlas connection, concurrency test or replica failover was performed. Validators do not enforce identity authorization, foreign keys or scheduling conflicts. No production-readiness claim is made.

## Before submission

Both briefs assign zero to AI-generated work without genuine student contribution. Independently review and change the design where justified, test it, and explain the actual contributions in both AI usage sections. Confirm the two-group arrangement and resolve any actual feedback, regenerate the PDFs and check page counts. Create the team repository, give the instructor read access and verify the LMS links. GitHub access, LMS submission and student defenses have not been verified.

## Submission checklist

- [x] Five entities, four reference paths and one embedded vacancy location agree across the ERD, CRDs, schema and queries.
- [x] The clean build, validator rejections, unique keys, ten CRUD files, driver and repeat build were checked locally.
- [x] Both report lengths and the six-slide limit were checked. Dates and direct links appear in the platform comparison.
- [ ] Document genuine changes and verification by each student in both AI usage sections.
- [ ] Confirm the mixed groups SE-2534 and SE-2508, filename convention and any actual instructor feedback.
- [ ] Verify repository access and each LMS upload before the deadline.
- [ ] Rehearse the reset, two live queries, individual edits and defense on the actual presentation computer.
