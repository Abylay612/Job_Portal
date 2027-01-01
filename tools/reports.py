from pathlib import Path as P
import json,html,os
from playwright.sync_api import sync_playwright
esc=html.escape
css=P('tools/print.css').read_text()
def cover(title,sub):
 global pages,short
 short=title
 members=[('Askarova Zeinep','SE-2534','zeynepaskar'),('Abylay Opayev','SE-2534','devsome187'),('Abylay Maksutov','SE-2508','Abylay612')]
 people=''.join(f'<p><strong>{name}</strong><span>{group}</span><a href="https://github.com/{user}">github.com/{user}</a></p>' for name,group,user in members)
 pages=[f'''<section class="cover"><header><span>Advanced Databases (NoSQL)</span><span>RBDNoSQL 2217</span></header><div class="intro"><div class="meta">{title}</div><h1>Job Portal</h1><h2>{sub}</h2></div><div class="authors"><div class="meta">Team members</div>{people}</div><footer><span>Advanced Databases</span><span>Topic 11</span></footer></section>''']
def page(tag,title,body,cls=''):
 pages.append(f'<section class="{cls}"><header><span>{short.upper()}　 /　 {tag}</span><span>TOPIC 11</span></header><article><h1>{title}</h1>{body}</article><footer><span>RBDNoSQL 2217　  /　  JOB PORTAL</span><span>{len(pages):02}</span></footer></section>')
def table(t):
 return '<table>'+''.join('<tr>'+''.join(f'<{k}>{c}</{k}>' for c in row.split('|'))+'</tr>' for i,row in enumerate(t.splitlines()) for k in ['th' if not i else 'td'])+'</table>'
def code(t):return '<pre>'+esc(t.strip())+'</pre>'
def img(n):return f'<img src="{n}.svg">'
def save(path):
 P(path+'.html').write_text('<!doctype html><meta charset="utf-8"><title>'+short+' | Job Portal</title><style>'+css+'</style><body class="'+('a3' if 'a3/' in path else 'mid')+'">'+''.join(pages)+'</body>' )
def sample(n):return json.loads(P('data/samples/'+n+'.json').read_text())
def doc(d):
 return code('{\n'+',\n'.join('  "'+k+'": '+json.dumps(v) for k,v in d.items())+'\n}')
def query(i):return next(P('queries/midterm').glob(f'q{i:02}_*.js'))
cover('Assignment 3','Data Modeling<br>How to Think in Documents')
page('STEP 1','Evaluate the application workload','''<p>Candidates browse jobs, apply and check decisions. Recruiters publish vacancies, compare applicants and schedule interviews. Administrators correct employer records and remove abandoned drafts. The portal depends on responsive discovery and a trustworthy submission record.</p>
<h2>Capacity assumptions</h2><p>Assume 200 employers, six postings each and 10,000 candidates (50 per employer). Each posting attracts 25 applications. If 20% reach interview and a quarter of those have a second round, each application generates 0.25 rounds on average. Add 100 employers per year plus 30 candidates and five postings daily, with no removals.</p>'''+table("""Entity|Today|After 365 days|BSON bytes¹|Annual increment
Companies|200|300|87|100
Vacancies|1,200|3,025|217|1,825
Candidates|10,000|20,950|152|10,950
Applications|30,000|75,625|109|45,625
Interviews|7,500|18,906|99|11,406""")+'''<p class="small">¹ Mean BSON bytes rounded to integers. Round counts use the nearest whole number. Counts × bytes give about 5.81 MB today and 13.98 MB after one year, before indexes, compression, replication or backups. CV files are outside scope.</p>
<h2>Operations ranked by business impact</h2>'''+table("""#|Action|Type|Per day|Target or guarantee
1|Find newest flexible jobs in a city|Read|12,000|p95 &lt;100 ms, current open listings
2|Track recent applications|Read|1,500|p95 &lt;150 ms, latest stage
3|Review candidates for one job|Read|600|p95 &lt;200 ms, current profiles
4|Submit an application|Write|125|Durable, unique per pair
5|Advance a submission|Write|100|Durable, check prior stage
6|Book interview rounds|Write|≈31 slots|Durable, verify application
7|Count a vacancy detail view|Write|3,000|Atomic, occasional loss tolerable
8|Filter flexible jobs by salary|Read|900|p95 &lt;200 ms, current pay
9|Publish a vacancy|Write|5|Durable, validate employer
10|Remove a stale draft|Write|2|Durable, confirm draft state
11|Correct an employer name|Write|1/30|Durable, reconcile in 1 hour
12|Inspect one job’s view total|Read|60|p95 &lt;100 ms, approximate""")+'''<p>Assume 1,500 daily visitors each run eight searches and one status check. Of searches, 25% lead to views and 7.5% to salary filters. Sixty recruiters open ten queues each. Five listings × 25 submissions imply 125 writes, 80% reviewed. Each recruiter checks one total. Admin rates are estimates. Durable writes target journaled majority acknowledgement on a replica set. Targets are estimates.</p>''','tight')
page('STEP 2','Map entities and relationships',img('ERD')+'''<p class="small">Figure 1. Conceptual ERD. Each child has one parent on each indicated edge. Zero to many includes new parents without children. Skill labels are candidate attributes.</p>
<h2>Company publishes vacancies</h2><p>A company has zero or more postings, six today on average and potentially thousands over time. The primary search needs the name. Postings are independently filtered by city and pay and close independently of company edits. Reference the employer from each posting and embed only its identity and display name.</p>
<h2>Work location as a vacancy attribute</h2><p>Each vacancy embeds one location object, including a hiring city for remote work. The main search filters on both fields. Users filter by city and mode but never fetch or edit this value separately. Embed the two fields together.</p>
<h2>Candidate submits applications</h2><p>A candidate has zero or more applications, initially three on average. The recruiter needs the current name and skills with a shortlist. Candidates search their own history independently, and profile edits do not change submission stages. Reference the candidate and join only the visible page.</p>
<h2>Vacancy receives applications</h2><p>A posting receives zero or more submissions, 25 on average, with a long tail. Candidate history needs job titles, but browsing a posting never needs its full queue. Recruiters filter submissions separately and update stages frequently. Reference the vacancy from each application.</p>''','tight')
page('STEP 2','Collection Relationship Diagram',img('CRD')+'''<p class="small">Figure 2. The physical model. Each reference stores one ObjectId on the many side. The candidate and vacancy form a unique pair inside applications.</p>
<h2>Application leads to interviews</h2><p>Each application can have multiple interviews. Most have none. Shortlisted candidates usually have one or two, and a case may reopen. The status page needs only the current stage. Recruiters query appointments by time and reschedule them independently. Store each round separately with an application reference.</p>
<h2>Candidate and vacancy form a many-to-many relationship</h2><p>The two sides meet in operations 2 and 3, which start from opposite directions. Both profiles and vacancies have independent searches and lifecycles. A candidate may apply to many roles and each role may attract many candidates. The association has its own date and stage, so use an application document with two references. A unique pair prevents duplicate submissions.</p>
<h2>Candidate owns skill labels</h2><p>Shortlists read skills with the person. No independent skill catalogue exists, and a label changes only with a profile edit. Embed 1–12 distinct strings per candidate. A later requirement for shared translations or certification records would justify separate entities.</p>
<aside>Only the name is duplicated across collections. The company record is authoritative. Each vacancy owns its location and counter. No parent stores a growing list of children.</aside>''','tight')
def block(n,fields,notes):
 return '<h2>'+n+'</h2>'+table('Field|BSON type|Allowed values or limits\n'+fields)+doc(sample(n))+'<p>'+notes+'</p>'
page('STEP 3','Finalize each collection','''<p>All listed fields, including nested fields, are required. Objects are closed. Dates are BSON dates in UTC. Examples use Extended JSON. Each collection has its standard unique _id index. The two business uniqueness constraints are implemented now. Other indexes are Endterm proposals.</p>'''+block('companies','''_id|objectId|Unique company identity
name|string|3–80 characters
sector|string|2–40 characters
createdAt|date|Registration instant''','Operations 9 and 11 resolve a company by _id. No further index is needed for these operations. New postings live separately, so adding a vacancy does not enlarge the master record.')+block('candidates','''_id|objectId|Unique candidate identity
name|string|3–80 characters
email|string|6–120, format below, unique
skills|array of string|1–12 unique labels, 1–32 characters each
joinedAt|date|Registration instant''','Operations 3 and 4 use _id for profile lookup and identity checks. The unique {email:1} index protects identity at registration. Normalize case before a production write. The skills cap bounds profile size and application history stays separate.')+code('Email pattern    ^[^@ ]+@[^@ ]+[.][a-z]+$'),'tight compact')
page('STEP 3','Vacancy documents',block('vacancies','''_id|objectId|Unique vacancy identity
company|object|Exactly _id and name
company._id|objectId|Company reference
company.name|string|3–80 characters
title|string|3–90 characters
location|object|Exactly city and mode
location.city|string|2–50 characters
location.mode|string|remote, hybrid, onsite
monthlyKzt|int|85,000–5,000,000 inclusive
status|string|draft, open, closed
createdAt|date|Creation instant
views|int|0–2,000,000,000 inclusive''','Operations 1, 2, 4 and 7–12 touch this collection. The pay interval is a product assumption for full-time monthly offers. A draft may be deleted only after confirming it has no submissions. No applications or view events accumulate inside a vacancy. Migrate the counter to long before it approaches its limit.')+'''<h2>Proposed access paths</h2>'''+code('''1   {status:1,"location.city":1,createdAt:-1,_id:-1}
8   {status:1,monthlyKzt:-1,_id:1}
10  {status:1,createdAt:1}
11  {"company._id":1}''')+'''<p>For operation 1, equality fixes the city and state before the ordered scan. Mode remains a residual filter. For operation 8, prefer status equality if the enum remains closed. Compare plans before adding a salary index. Use _id for individual reads, counters and deletion. The date index supports finding stale drafts before Q08.</p>''','tight')
page('STEP 3','Applications and interviews',block('applications','''_id|objectId|Unique submission identity
candidateId|objectId|Candidate reference
vacancyId|objectId|Vacancy reference
appliedAt|date|Submission instant
stage|string|submitted, review, interview, rejected, hired''','Operations 2–6. The unique {candidateId:1,vacancyId:1} index enforces one application per pair. Use _id with a stage precondition for operation 5. Paginate history and review queues with the indexes below. Store the current stage only. A future audit trail belongs in a separate event collection.')+code('''2   {candidateId:1,appliedAt:-1,_id:-1}
3   {vacancyId:1,appliedAt:-1,_id:-1}''')+block('interviews','''_id|objectId|Unique round identity
applicationId|objectId|Application reference
startsAt|date|Scheduled start instant
minutes|int|15–180 inclusive
channel|string|video, office, phone''','Operation 6. Plan {applicationId:1,startsAt:1} for prior rounds and {startsAt:1} for calendar windows if demand warrants it. Each round adds a document. This keeps rescheduling local even when a case spans several months.'),'tight compact')
v=sample('vacancies')
before={**v,'company':{'_id':v['company']['_id']}}
page('STEP 4','Apply design patterns','''<h2>Extended Reference for search cards</h2><p>Operation 1 runs about 12,000 times a day. The user needs the employer name beside every title. A bare reference would require a join or a second request for the page of employer identities. The rest of the company profile adds no value here.</p><h2>Before · identity only</h2>'''+doc(before)+'''<h2>After · identity and display name</h2>'''+doc(v)+'''<h2>Effect on the workload</h2><p>Search can filter, sort and project from vacancies alone. For two cards this removes up to two employer matches per request, or up to 24,000 matches per day. This is a logical comparison. A server-side join could also fit into one network request.</p>
<h2>Consistency cost</h2><p>Every vacancy now stores an extra name. Operation 11 writes the master first, then refreshes all vacancies with that company ID. Partial failure may expose two names at once. Reconcile against the current master, retry the idempotent update and verify the copies. Serialize competing renames or add a version check. At one correction per month, the read benefit plausibly outweighs the copy maintenance.</p>''','compact')
page('STEP 4','Computed view totals','''<p>A recruiter checks whether a vacancy has reached an audience before revising its title. Operation 12 needs a total. In an event-only design the portal must count all matching visits for each check. A popular role could have thousands of visits and few applications.</p><h2>Before · vacancy plus one of many event records</h2>'''+doc({k:x for k,x in v.items() if k!='views'})+doc({'vacancyId':v['_id'],'viewedAt':{'$date':'2026-09-30T10:20:00.000Z'}})+'''<h2>After · running total in the vacancy</h2>'''+doc(v)+'''<p>Operation 7 increments views on an open posting. Operation 12 can now read a single stored value, even after thousands of visits. The example represents 868 counted visits.</p>'''+code('db.vacancies.findOne({_id:ObjectId("300000000000000000000001")},\n  {_id:0,views:1})')+'''<h2>Consistency cost</h2><p>Each detail event creates a write. Atomic increments avoid lost concurrent increments, but replaying a request can overcount. No raw event stream remains for deduplication, historical charts or exact reconstruction. This is suitable for approximate engagement only. If audited totals become necessary, retain events with unique IDs and compute reconciled daily totals.</p>''','compact')
page('STEP 5','Evaluate the model','''<p>These are the exact three highest-ranked operations. The samples form one linked set and satisfy each filter. In the full dataset, newer matches can displace a sample from the first page.</p>'''+''.join('<h2>'+label+'</h2>'+code(query(i).read_text())+'<p>'+note+'</p>' for i,label,note in [(1,'1　Candidate search','The sample analyst vacancy qualifies. Only the two newest cards are returned, with no join. The identity tie-breaker makes equal dates deterministic.'),(2,'2　Candidate history','Aida’s application points to Steppe Systems. Look up only the two selected vacancies. Titles are live values, so the screen cannot reproduce a historical offer after an edit.'),(3,'3　Recruiter review','The sample interview stage passes the exclusion filter. Join to candidates for current skills without copying email addresses. Missing parents would disappear at $unwind, so a separate integrity check is essential.')]),'compact tight')
ai='''<h2>AI usage and individual contributions</h2><p>OpenAI ChatGPT (Codex) drafted the reports, diagrams and code and ran the local tests. The AI-assisted review corrected the location model, separated interview reach from round volume and added an audit of stored data and indexes.</p><p><b>Individual record.</b> Askarova Zeinep, Abylay Opayev and Abylay Maksutov are listed as team members. No individual code changes, written revisions or test runs were documented for any of the three. The reported checks are automated runs. Presentation roles do not establish authorship.</p>'''
page('STEP 5','Critical evaluation','''<h2>Chosen approach · a bit of both</h2><p>Each independently queried entity has a collection. Companies own their names, candidates own their skills, vacancies own their terms, applications own stage changes and interviews own scheduling. Location and skill values fit their parents. Only display names and engagement totals justify extra write work.</p>
<p>A fully referenced model would make company corrections simpler but would put employer resolution on every search. Copying entire profiles into applications would accelerate the queue at the expense of stale skills and wider exposure of personal data. At the assumed volume, one selective join on the two secondary reads is a reasonable compromise.</p>
<h2>Comparison with a relational design</h2>'''+table("""Concern|Normalized relational model|Chosen document model
Search|Join vacancies to companies on a foreign key.|Read projected vacancy cards directly.
Skills|Join candidate, skill and mapping rows for a shared catalogue.|Read a bounded array. Spelling variants need application rules.
Applications|A unique pair and foreign keys protect the link.|A unique pair blocks duplicates. Parent existence needs separate checks.
Renames|Update the authoritative row once.|Update the master and refresh all copied names.
Concurrency|A transaction can coordinate a closure and submission.|A stage change is atomic. Cross-document invariants need coordination.""")+'''<h2>Where the design could fail</h2><p>For a small installation, indexed SQL joins may already meet all targets. The current tests establish correctness on synthetic records only. Compare p95 latency, examined keys, documents returned and rename costs at forecast scale before claiming a speed advantage. If hiring requires immutable offers or strict historical audit, add versioned terms and an event history.</p><p class="small">Method and terminology follow the supplied Assignment 3 brief and its reference to Yulia Genkina’s <a href="https://www.youtube.com/watch?v=3GHZd0zv170">MongoDB Data Modeling</a>. See also <a href="https://www.mongodb.com/docs/manual/data-modeling/">MongoDB Data Modeling</a>.</p>'''+ai,'tight')
save('docs/a3/A3_Askarova_Zeinep_SE-2534')
cover('Midterm Project','From Data Model to Working Database')
page('01　PROJECT FRAMING','Recruitment workflows','''<p>The portal helps candidates find suitable vacancies and follow their applications. Recruiters use a common queue to review profiles and book interviews, while administrators maintain employer records and remove obsolete drafts.</p>
<h2>Why this workload suits MongoDB</h2><p>The design targets 12,000 city searches per day and only about one employer rename per month. A vacancy contains its hiring location, current pay and employer label. One projected find supplies a card. A candidate’s skill list is limited to twelve labels, while submissions grow independently. An atomic stage update checks the old stage and changes only one document.</p>
<p>Relational foreign keys would protect cross-record links more directly. Here the application must check ownership, parent existence and state. The advantage of the chosen structure is concentrated in search and bounded profile reads.</p>
<h2>What comparable platforms show</h2>'''+table("""Platform|Visible workflow|Implication for this model
LinkedIn Jobs [1]|A job seeker narrows a search using location and filters such as Easy Apply.|Filtering needs searchable job attributes. Our results combine city, mode, role, pay and employer. All applications use the portal, so we omit a separate application-channel flag.
Indeed [2]|The Applied tab groups previous applications and displays progress where updates are available. Off-site applications can lack status information.|A useful history needs candidate identity, job context and stage together. We store the submission stage locally and join the visible page to vacancies for current titles.""")+'''<p>These are inferences about screen requirements. Neither interface reveals the vendor’s storage engine or whether it duplicates fields.</p>
<h2>What this portal does differently</h2><p>Recruiters enter a single monthly KZT amount for every published role. This makes salary comparisons explicit within the pilot. Every application is submitted internally and has a required stage. The trade-off is narrower coverage, since external application links, ranges and multi-currency offers are outside the model.</p>
<aside><b>Scope</b>　The prototype covers the database and driver. Authentication, a web UI and calendar conflict detection remain outside scope.</aside>
<p class="small">[1] LinkedIn Help. <i>Filter and sort job search results</i>. Accessed 1 January 2027.<br><a style="overflow-wrap:anywhere" href="https://www.linkedin.com/help/linkedin/answer/a507441/filter-and-sort-job-search-results?lang=en">https://www.linkedin.com/help/linkedin/answer/a507441/filter-and-sort-job-search-results?lang=en</a><br>[2] Indeed Help Center. <i>My Jobs: Managing Applied Jobs</i>. Accessed 1 January 2027.<br><a style="overflow-wrap:anywhere" href="https://www.indeed.com/help/job-seekers/articles/4412589551757-my-jobs-managing-applied-jobs">https://www.indeed.com/help/job-seekers/articles/4412589551757-my-jobs-managing-applied-jobs</a></p>''','tight')
page('01　PROJECT FRAMING','UML diagrams','''<h2>Use case diagram</h2>'''+img('Use_Cases')+'''<p>Numbers identify the 12 operations ranked in Assignment 3. Each actor connects to the tasks that role performs.</p><h2>Sequence diagram for operation 1</h2>'''+img('Sequence')+'''<p>Solid arrows show requests. Dashed arrows show responses. One find command returns up to two cards with employer names. Opening a job separately triggers the view counter.</p>''','tight')
page('02　FINAL MODEL','Final Collection Relationship Diagram',img('Final_CRD')+'''<h2>Change record since Assignment 3</h2><p>The earlier ERD showed location as a separate entity. The revised ERD treats it as a composite vacancy attribute. Both the validator and Q01 already use location.city and location.mode, so no migration was needed. The five collections and four reference paths match the revised Assignment 3. No instructor feedback was supplied.</p>
<h2>Implementation choices</h2><p>The baseline audit checks five default _id indexes and two unique indexes, on candidate email and the candidate–vacancy pair. Search, queue and calendar indexes remain proposals for the Endterm, where execution plans can be compared. The loader uses BSON ObjectIds and UTC dates throughout.</p>
<h2>Consistency boundaries</h2><p>A company owns its current name. Vacancy documents duplicate only this name alongside the reference. A candidate’s current skills are joined when needed. Each submission stores a stage, and each interview has its own start time. Updating an interview does not automatically change the submission.</p>
<aside>Operation 11 may temporarily leave stale names. A failed second write requires a fresh read of the company followed by another update of the matching vacancies. The verification script checks both references and copied values.</aside>''')
schema=P('schema/create_collections.js').read_text()
page('03　COLLECTIONS AND SCHEMA VALIDATION','Five strict validators','''<p>Every property shown below is required. The object helper also rejects undeclared keys at both levels. Int32 keeps monetary units, durations and counters integral. The date rule prevents ordinary strings from entering date indexes.</p>'''+code(schema[schema.index('const id'):schema.index('db.applications.createIndex')])+'''<h2>Rejected insert</h2>'''+code(P('schema/reject.js').read_text().split('try {')[1].split('throw Error')[0])+'''<p>The test caught <b>121 Document failed validation</b>. The error details identified <b>uniqueItems</b>. Both strings are individually valid, but repeating SQL violates the array rule. The test fails if the insert succeeds or a different rule triggers rejection.</p><p class="small">Source files: schema/create_collections.js and schema/reject.js. See <a href="https://www.mongodb.com/docs/manual/core/schema-validation/specify-json-schema/json-schema-tips/">MongoDB, Tips for JSON Schema Validation</a> for closed objects and _id.</p>''','compact tight')
page('04　DATA POPULATION AND IMPORT','A reproducible recruitment cohort','''<p>The JavaScript generator (seed 2217) uses fictional profiles, skewed employer and vacancy popularity, and a preference for skill matches. Applications span 4 January to 11 December 2026. Interviews follow submissions. The build imported companies with mongoimport and loaded the other four collections with insertMany after parsing Extended JSON. Four $lookup checks returned zero orphaned links before and after the demonstrations. Counts precede demo writes.</p>'''+table('''Collection|Count|Distribution or control
companies|24|Six regional names × four sectors
vacancies|180|174 non-drafts and six drafts
candidates|400|20 × 20 fictional name combinations
applications|1,800|Median 9 per non-draft, maximum 63
interviews|424|252 applications with one round and 86 with two
Total|2,828|Recreated from the same seed''')+'''<h2>Interview reach and appointment volume</h2><p>338 of 1,800 applications reached an interview (18.78%). They generated 424 rounds, or 23.56 per 100 applications. The capacity model assumes 20% reach and 25 rounds per 100. The generator uses stage-dependent selection and a 24% chance of a second round. The audit counts distinct application IDs separately from appointments.</p><h2>Integrity test</h2>'''+code(P('data/verify.js').read_text().split('const drift')[0])+'''<p>The left join keeps each source record. A missing first array element signals a missing parent. A separate comparison detects copied names that differ from the master. Neither test prevents a concurrent deletion after verification.</p>
<h2>How to read the evidence</h2><p>The screenshots capture live mongosh results in a browser console, in file order after a fresh load. Compact JSON displays ObjectIds as hexadecimal strings.</p>
<p class="small">The cohort is synthetic. No real personal records were used.</p>''','tight compact')
notes=['Both results meet the city and mode conditions. The projection excludes the company ID. The newest creation date wins, then the larger _id.','Two different employers have the same role title. Sorting and limiting before the lookup restricts the join to the visible applications.','The negative filter excludes terminal stages. The projection reveals the skills needed for review and omits contact details.','The chosen pair is absent in the seed. A second submission is blocked by the unique index. Production must also verify identity and vacancy availability.','The parent already has an interview stage. Both follow-ups were inserted. A batch may partly succeed, so retry only missing rounds by ID.','The filter checks the previous state. One document changed. A repeated command matches zero documents, preventing a stale transition.','The increment changed one open vacancy. Atomicity prevents lost increments. A replay can still count an event twice.','The targeted draft has no seeded applications. The date and state predicates protect live vacancies. The delete removes exactly one record.','The master matched once and 42 names changed. If propagation fails, reread the current name, reapply it to every matching vacancy and run the drift check.','The band excludes 500,000 and includes 950,000. The two state exclusions leave only open records under the current enum. Equality would be simpler in production.']
for j,title in enumerate(['Search and application history','Review and submission','Interview scheduling and stage control','Engagement and draft removal','Employer corrections and pay filters']):
 content=''
 for i in [j*2+1,j*2+2]:
  f=query(i);head,body=f.read_text().split('\n',1)
  content+='<h2>'+esc(head[3:])+'</h2>'+code(body)+f'<img src="evidence/{f.stem}.png"><p>'+notes[i-1]+'</p>'
 page('05　CRUD OPERATIONS',title,content,'query')
page('05　APPLICATION INTEGRATION','Driver execution and reproducibility','''<p>The Node.js program reads MONGODB_URI from the environment. It runs Q01 and Q07 as independent business actions, verifies one changed record and closes its client in a finally block. The demonstration uses a known detail ID, independent of the search card projection.</p>'''+code(P('app/index.js').read_text())+'''<h2>Observed run</h2><p>After Q09, the driver returned QA Engineer at Steppe Learning and Cloud Engineer at Steppe Digital Systems. It printed “Views incremented 1”. The final reference and copied-name checks passed. A drop of the disposable database followed by a clean build restored the original five counts.</p>
<h2>Test environment and limitations</h2><p>MongoDB Community 8.0.12 ran as a local standalone with TCP only. The sandbox lacks Linux CPU topology information, so the test copy of the server read the available CPU range from a local file instead. The repository uses standard MongoDB commands. No Atlas, replica failover, throughput or latency test was performed. A standalone majority is a single node.</p>'''+ai,'tight compact')
save('docs/midterm/Midterm_Askarova_Opayev_SE-2534')
def render():
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--disable-gpu'])
  p=b.new_page()
  for f in P('docs').glob('*/*.html'):
   p.goto(f.resolve().as_uri());p.emulate_media(media='print');p.evaluate('document.fonts.ready')
   print(f,p.evaluate('''Array.from(document.querySelectorAll("article")).map(x=>Math.round(x.nextElementSibling.getBoundingClientRect().top-x.getBoundingClientRect().bottom))'''))
   assert p.evaluate('Array.from(document.images).every(i=>i.naturalWidth>0)')
   p.pdf(path=str(f.with_suffix('.pdf')),print_background=True,prefer_css_page_size=True)
  b.close()
if __name__=='__main__':render()
