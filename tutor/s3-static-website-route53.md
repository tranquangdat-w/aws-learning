# Socratic Tutor State — S3 static website + Route 53 not loading

Last saved: 2026-12-10

```
SOCRATIC-TUTOR STATE
topic: New bucket "www.tutorialsdojo.com" in us-west-2, static website hosting enabled, index.html
       uploaded; domain registered in Route 53; next day Alias record -> S3 website endpoint
       http://www.tutorialsdojo.com.s3-website-us-west-2.amazonaws.com. Neither tutorialsdojo.com
       nor www works. MOST likely cause?
       Options: A = bucket has no public read access; B = error.html not set (claimed required);
       C = Route 53 still propagating, wait 12h; D = URL needs /index.html.
       Correct = A (not yet revealed to user).
language: Vietnamese
target: 4/5 on every subskill
status: PAUSED by user. Question DONE (picked A, ruled out B/C/D; transfer passed). 3 and 4 still 3/5

skill map:
1. Static website hosting: index (required) vs error doc (optional)   4/5
2. S3 access: default private, Block Public Access, bucket policy     4/5
3. Website endpoint vs REST endpoint                                   3/5
4. Route 53 Alias to S3 website: bucket name must equal domain         3/5
5. DNS propagation (Route 53 ~60s vs NS/TTL delays)                    4/5
6. Apex (tutorialsdojo.com) vs www                                     4/5
7. Diagnose by HTTP code (403/404) + ruling out options                4/5

covered (diagnostic):
- Q1 new bucket, stranger opens object URL -> 403, default private, needs GetObject (right; did not
  mention anonymous needs bucket policy Principal "*" + Block Public Access off).
- Q2 index required, error doc optional (right); didn't know what users see without error doc
  (S3 default 404 page).
- Q3 Route 53 record change: <=60s (right); said 24-48h "can't happen" (wrong: NS change at
  registrar / long cached TTL).
- Q4 bucket name must match record name for Alias to S3 website: didn't know.
- Q5 apex vs www: didn't know (needs second bucket tutorialsdojo.com + redirect, or same bucket
  can't serve both names; Alias at apex).

covered (teaching):
- Subskill 2: BPA 4 switches taught. Predicted "policy saved but visitors fail" with all on (wrong:
  BlockPublicPolicy rejects the save, Access Denied). Then right: BlockPublicPolicy acts at save;
  RestrictPublicBuckets blocks anonymous at access; min off = both (said only Restrict, clarified).
- Subskill 4: taught Host header -> bucket name = host name; Route 53 only lists same-name buckets.
  User: www config doesn't violate; apex request looks for bucket "tutorialsdojo.com", doesn't
  exist (right). Added: no apex record exists, so DNS fails first.
- Subskill 6: didn't know apex fix -> explained redirect bucket "tutorialsdojo.com" (website
  hosting = redirect to www, 301) + Alias at apex.
- Spaced review from route53-overview: FORGOT why apex needs Alias not CNAME; after hint (NS/SOA
  at apex + CNAME exclusivity) still confused, said "Alias points to AWS service not domain" ->
  explained directly. User didn't know what apex / SOA are -> explained (apex = registered name,
  NS + SOA auto at apex). Re-test: CNAME ok for www (no NS/SOA), not apex (right).
- Subskill 3 taught (REST vs website endpoint table). User ruled out D: website endpoint serves
  index.html for "/" (right). Devil's advocate /index.html w/o public access -> blocked by
  permissions (right, but said S3 "can't find bucket"; corrected). 403 = exists but denied,
  404 = no such bucket (right).
- B ruled out: error doc optional, homepage unaffected (right; taught S3 default 404 page).
- C ruled out: Route 53 record change ~60s, record created next day -> 12h wait baseless; DNS not
  resolving gives NXDOMAIN, not a 403 from S3 (right).
- RECAP (unprompted): A right; B optional error doc; C ~60s; D "S3 looks for bucket + file" (thin;
  user objected that index doc is configured by us -> clarified configured name + auto-served).
  Exact fix: couldn't name BPA switches ("blockconfigpolicy") -> user skipped (recognition is
  enough, saved as feedback memory); no mention of bucket policy Principal * GetObject.
  Apex fix unprompted: redirect bucket + Alias (right). Root cause: 403 + BPA (right; omitted
  bucket policy). Alias-vs-CNAME reason not restated.
- TRANSFER (company-site-prod not listed as Alias target): picked B (name mismatch) right; ruled out
  A (direct URL works) and C right. D: thought CNAME makes S3 look up company-site-prod (URL
  rewrite misconception); couldn't say Host header after narrowing -> explained (DNS gives IP only,
  Host = typed name -> 404 NoSuchBucket; name rule applies to CNAME too). Re-test: bucket
  www.example.com + CNAME -> Host www.example.com, works (right).
- User asked if the S3 website IP is a per-bucket server -> showed via dig that different bucket
  names resolve to the same shared IPs (wildcard DNS), so S3 picks the bucket by Host header.
- User asked whether missing apex bucket/record could cause the apex failure -> yes (it does), but
  it doesn't explain www's 403; A targets www. (Tutor first misread it as "is this the answer".)
- Review subskill 2 unprompted: BPA off but no bucket policy -> still error, BPA only removes the
  block, bucket policy is what grants access (right) -> 4/5.
- Review subskill 6 unprompted: CNAME at apex fails because NS + SOA exist there (right, typos);
  Alias works because it "uses the IP directly" (= A record; accepted) -> 4/5.

weak spots / misconceptions:
- Thought CNAME rewrites the URL / Host header to the target name.
- 24-48h propagation thought impossible.
- Apex Alias vs CNAME reason forgotten (CNAME can't coexist with NS/SOA; Alias is an A record).

next (resume here):
1. Pending: subskill 3 review - HTTPS for S3 website endpoint (not supported -> CloudFront).
   Then subskill 4 unprompted review (Host header / bucket name).
2. Review later: Host header (CNAME doesn't rewrite URL);: bucket policy needed besides BPA off; Alias vs CNAME at apex (NS/SOA). Still untaught: 24-48h = NS change at registrar / long TTL cache.
```
