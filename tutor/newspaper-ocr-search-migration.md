# Socratic Tutor State — Newspaper archive OCR + search migration

Last saved: 2026-12-10

```
SOCRATIC-TUTOR STATE
topic: Print media company, on-prem web app: global users search back catalog + retrieve scanned
       newspaper pages (PNG); OCR software license expiring; move to AWS, scalable/durable/HA.
       Options: A = S3 + CloudFront for images, Elastic Beanstalk multi-AZ for the site,
           CloudSearch for queries, Textract for OCR;
       B = S3 images + S3 static site, Kendra search, lifecycle -> Glacier after 3 months, Glacier Select;
       C = CloudFormation EC2 + ALB + NGINX + open-source search, images on EBS + Data Lifecycle Manager;
       D = S3 Intelligent-Tiering, migrate app + OCR software to ASG of Spot EC2 multi-AZ + ALB,
           Rekognition for text.
       Correct = A (user already knew the answer; goal is the reasoning).
language: Vietnamese
target: 4/5 on every subskill
status: PAUSED by user after transfer pick ("that's enough"); question not formally done

skill map:
1. S3 + CloudFront to store/serve images globally            4/5
2. Elastic Beanstalk multi-AZ (ALB + ASG) for HA web tier     3/5
3. Search service: CloudSearch (vs Kendra / OpenSearch)       3/5
4. OCR service: Textract vs Rekognition DetectText            3/5
5. Storage by access pattern: S3 vs EBS vs Glacier            3/5
6. Spot Instances for a production web tier                   3/5
7. Ruling out wrong options                                   3/5   (D fully ruled out, with prompts)

covered (diagnostic):
- Q1 flow: user said web -> check CloudFront cache -> else S3 "search with CloudSearch"; Textract
  extracts catalog on upload, stores it back to S3, CloudSearch searches that.
- Q2 Textract vs Rekognition: "Textract model trained on more text, more accurate" (vague).
- Q3 EBS vs S3: EBS costlier, harder to scale, AZ-scoped vs S3 regional, one instance per volume so
  no sharing -> duplicate data. Did not mention durability (11 nines). Multi-Attach edge case untaught.
- Q4 Spot: "time to relaunch, interrupts users" (vague, no mechanism).
- Q5 Glacier in B: searched often -> slow retrieval + retrieval cost (correct core). Did not mention
  Glacier Select only queries CSV/JSON-like data, can't search PNG.

weak spots / misconceptions:
- Thinks CloudSearch searches inside S3; actually CloudSearch holds its own index (documents
  uploaded into a search domain); app queries the domain, gets back IDs/S3 keys.
- Request flow order confused: search request goes to the app (Beanstalk), not CloudFront -> S3.
  After 2 narrowing questions still said "S3 calls OpenSearch" -> explained directly (S3 is passive
  storage; app on Beanstalk queries CloudSearch, gets s3_key, renders CloudFront image URLs).
  Also uses "OpenSearch" for A's CloudSearch interchangeably.
- Textract vs Rekognition: can't name concrete difference (DetectText ~100 words/image, scene text;
  Textract = documents, dense text, layout/columns, tables/forms, async multi-page).
- Spot: no mechanism (2-min notice, capacity reclaimed across pools/AZs at once, ASG may find no
  Spot capacity -> full outage).

- User dislikes repeating explanations already given; wants doc citations for mechanism claims.

covered (teaching):
- After explanation, user correctly said: Beanstalk down -> CloudFront image link still works (origin
  S3, even on cache miss, Beanstalk not on that path); search fails. Defended vs devil's advocate.
  Not yet unprompted recall of the two-path flow.
- Subskill 4 taught (DetectText <=100 words, scene text; Textract docs/layout/forms/tables/async
  multi-page). User: plates -> Rekognition (right); checks -> Textract but reason "async for many
  checks" (wrong: async is for multi-page files); newspaper -> Textract. Had to be pushed to compute
  100/2500 -> 96% lost ("lazy to calculate"); then correctly said search engine returns nothing
  because words never got indexed (loss at ingest). Still says "OpenSearch" for CloudSearch and
  "100 characters" for 100 words. Check reason: "info + layout" (close; precise = FORMS key-value
  pairs / Queries).
- Subskill 6 taught (2-min notice, reclaim when AWS needs capacity). User: no capacity -> ASG can't
  replace -> all AZs down (right). Devil's advocate "mixed 2 On-Demand + Spot": user first argued
  overload (weak), then with a pointer to own first message named expiring OCR license; recalled
  Rekognition 100 limit (said "characters" again, should be words); with "6 columns" hint said
  DetectText has no column/reading order (right).
- Subskill 5 taught (S3 11 nines over >=3 AZ; EBS 99.8-99.9%, io2 99.999%, single AZ; Multi-Attach
  io1/io2, <=16 Nitro, same AZ). User: Multi-Attach C still single AZ (right), cost (off-topic),
  "scale up to ASG max" (wrong) -> with narrowing: 17th instance can't attach (right).
  Viral image traffic: said EC2 must scale (contradicted own earlier answer); then valid nuance:
  HTML/search goes via EC2, image bytes via CloudFront->S3 (S3 auto-scales). Still says
  "works if CloudFront has cache" (cache miss -> S3 still works).
- User skipped an extra bandwidth calculation I invented (not in the exam question).
- Option B: user confused Glacier Select with lifecycle filtering -> explained (SQL inside a
  CSV-type archived object). User then said correctly PNG can't be queried. User asked to skip
  Glacier/S3 Select as legacy (closed to new customers 07/2024; Athena instead). Missing OCR step in
  B was named in user's first message, not re-asked.
- Subskill 3: taught CloudSearch closed to new customers 07/2024 (OpenSearch modern equivalent);
  Kendra = ML NL enterprise search, connectors, expensive, internal docs. User picked Kendra for
  enterprise NL Q&A, OpenSearch for portal; reason (when pushed): cost + simple keyword query.
  Did not mention public/global users vs internal employees.
- RECAP 1 (unprompted): ingest + two paths right, incl. cache miss -> S3 (subskill 1 -> 4).
  Gaps: called A's engine OpenSearch; no mention of what search returns (s3 key -> CloudFront URL);
  HA of web tier not tied to Beanstalk multi-AZ; S3 durability stated as 99.999% (is 11 nines;
  99.99% is availability); B only "no OCR" (dropped Glacier flaw); C: no OCR + 16-instance cap but
  dropped single-AZ flaw (and C as written isn't Multi-Attach: plain EBS = 1 instance); D: all 3
  flaws but said Spot is "not durable" (it's availability) and "100 characters" again (3rd time).
- Durability vs availability: user correctly said Spot reclaim loses serving capacity -> violates HA;
  99.99% = S3 availability (explained 11 nines = durability).
- TRANSFER (law firm, 500k multi-page scanned PDF contracts, internal lawyers NL questions, rare
  after 1 year but ms access): options A Deep Archive / B Glacier Instant Retrieval + Textract async
  + Kendra + Beanstalk multi-AZ / C EBS io2 Multi-Attach 1 AZ / D Rekognition + Spot.
  User picked B (correct) but gave no reasons for A/C/D and stopped.

next (resume here):
1. Unprompted review later: redraw the two paths (search via ALB/Beanstalk/CloudSearch; image via
   CloudFront/S3). CloudSearch vs Kendra vs OpenSearch not yet taught.
2. On resume, spaced review: (a) why A/C/D of the law-firm variant fail (Deep Archive 12-48h vs
   ms; single AZ + 16 cap; DetectText 100 WORDS/no layout + Spot HA) and why Kendra fits there
   (internal users, NL questions) but not the newspaper portal; (b) C's single-AZ flaw and B's
   Glacier flaw in the original question; (c) "100 words" not characters; (d) name CloudSearch. Unprompted review of 4 later (key-value FORMS, async = multi-page, 100 WORDS). Then, 5 (durability + Multi-Attach),
   then walk all options, recap, transfer.
```
