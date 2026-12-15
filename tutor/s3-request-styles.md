# Socratic Tutor State — S3 request styles + bucket resolution

Last saved: 2026-12-10

```
SOCRATIC-TUTOR STATE
topic: S3 path-style vs virtual-hosted-style requests; how S3 resolves the bucket name from the
       Host header (3 rules); CNAME custom domains; HTTPS + dotted bucket names; legacy endpoints;
       dangling DNS. Source: user pasted "Virtual hosting of general purpose buckets" doc page.
       Follows tutor/s3-static-website-route53.md (Host header taught there).
language: Vietnamese
target: 4/5 on every subskill
status: PAUSED by user. 0-4 at 4/5; 5 and 7 at 3/5 (review next session); 6 skipped

skill map:
0. Bucket / key / prefix (flat namespace, "folders" = key prefix)     3/5
1. Path-style URL: bucket = first path segment, key = rest            4/5
2. Virtual-hosted-style URL: bucket in hostname, key = whole path     4/5
3. Host header rules (3 cases)                                        4/5
4. CNAME custom domain: bucket name == hostname                       4/5
5. HTTPS + dotted bucket names (wildcard = 1 label)                   3/5
6. Legacy endpoints / path-style deprecation (s3-region, global, 301/307/400)  0/5  SKIPPED by user for now
7. Dangling DNS / bucket takeover                                     3/5

covered (diagnostic):
- Q1 https://s3.us-west-2.amazonaws.com/photos/2024/cat.jpg: said path-style (right), bucket
  "2024", object "cat.jpg" (wrong: bucket photos, key 2024/cat.jpg).
- Q2 https://my-logs.s3.eu-west-1.amazonaws.com/app/2025/error.log: said path-style, bucket "app"
  (wrong: virtual-hosted, bucket my-logs, key app/2025/error.log).
- Q3 folders: S3 is flat ("float") with metadata (right); said "2024 is also an object" (only a
  console-created 0-byte "2024/" marker); didn't give the key "2024/cat.jpg".
- Q4 dotted bucket over HTTPS: said wildcard matches 1 label (right), didn't conclude cert error.

covered (teaching):
- URL anatomy taught. Parsed path vs virtual-hosted invoices URLs right; same object (right).
  logs.prod bucket + rule "everything before .s3.<region>.amazonaws.com" (right); called key
  "bucket name" once; copied 2025 as 2026 twice.
- Host header 3 rules table taught; classified (a) rule1 (b) rule2 (c) full lowercase host (right).
- HTTPS dotted: counted 3 labels; with narrowing concluded cert mismatch -> browser warning.
  Asked for docs: showed openssl SANs (s3.us-west-2.amazonaws.com + *.s3.us-west-2...); docs only
  state virtual-hosted+dots limitation (virtual hosting page, bucket naming rules). User: path-style
  host matches exact SAN (right).
- Subskill 6 skipped by user ("no need to learn it for now").
- Dangling DNS recall: attacker creates same-name bucket in same region (right); S3 picks by Host
  (right) but said names unique "per region" (wrong: globally unique); fix = delete CNAME with
  bucket (right; better: delete DNS record first).
- INTEGRATIVE (static.shop.vn, 3 URLs): unprompted bucket static.shop.vn + key img/a.png for all,
  styles right (virtual-hosted / path / CNAME). HTTPS: first said all 3 fail (contradicted own
  earlier path-style conclusion); after step-by-step prompt: (1) fails, (2)(3) ok; (3) ok because
  plain HTTP. Never gave Host rule numbers (numbering not drilled, per recognition feedback).
- HTTPS on custom domain: said CloudFront (right) but "S3 doesn't support HTTPS" (contradiction),
  then "website endpoint" (CNAME targets REST) -> explained: browser checks typed name, S3 shows
  *.s3 cert; ACM cert in us-east-1 on CloudFront. Re-test: CNAME to path-style host doesn't help,
  "cert checked against the CNAME name, not the target" (right).

weak spots / misconceptions:
- Says "S3 doesn't support HTTPS" (only website endpoint lacks it; REST has it, but only *.s3 cert).
- Thought the cert comes "from CloudFront" (it's ACM, us-east-1).
- Said bucket names are unique per region (they are global).
- Picks a path segment near the file as the bucket; doesn't see bucket in hostname.
- Thinks "folder" is a separate object; key includes the prefix.

next (resume here):
1. Unprompted review of 5 (browser checks typed name; dotted bucket + virtual-hosted HTTPS fails;
   custom domain HTTPS = CloudFront + ACM us-east-1) and 7 (names globally unique; delete DNS first).
2. Subskill 6 (same-origin risk of path-style, legacy endpoints) skipped - offer later. Unprompted review of key vs bucket naming.
```
