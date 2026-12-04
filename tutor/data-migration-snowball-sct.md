# Socratic Tutor State — 60 TB Oracle DW -> Redshift (Snowball + SCT + DMS)

Last saved: 2026-12-04 (end of session 1)

```
SOCRATIC-TUTOR STATE
topic: Transfer-time math + migrating a large Oracle data warehouse to Redshift (SAA/SAP-style question)
language: Vietnamese
target: 4/5 on every subskill

skill map:
1. Unit conversion (bit/byte, Mbps, TB)      4/5 (independent)
2. Transfer-time calculation                 4/5 (independent)
3. Network vs Snowball                       3/5
4. SCT vs DMS roles                          3/5
5. Oracle -> Redshift (different engines)    3/5
6. Ongoing changes (CDC)                     4/5 (independent)
7. Ruling out wrong options                  3/5

covered:
- 1 Byte = 8 bit; "b" lowercase = bit (network speed), "B" uppercase = Byte (storage).
- Mega/giga prefix is the same for bit and byte -> Mbps -> MB/s is just /8.
- K/M/G/T: x1000 each step (exam approximation). 1 TB = 10^6 MB.
- Time = data / speed; seconds / 86400 = days.
  60 TB @ 50 Mbps (6.25 MB/s) = 9.6e6 s ~ 111 days. 60 TB @ 1 Gbps (125 MB/s) ~ 5.5 days.
  10 TB @ 100 Mbps (12.5 MB/s) = 8e5 s ~ 9.25 days.
- Original question answer: A (Snowball Edge + SCT extraction agents + DMS CDC).
  B: VPN over 50 Mbps -> ~111 days, too slow.
  C: Direct Connect fast enough, but costly, takes weeks-months to provision; Oracle RAC on EC2
     is a needless extra hop + Oracle license cost.
  D: needless RDS for Oracle hop + vague manual "copy missing updates over Internet".
- For DW -> Redshift, SCT + extraction agents migrate DATA too (agents -> Snowball -> S3 -> COPY
  into Redshift); DMS handles CDC of daily changes over the small link.
- Extraction agent on a separate server to avoid loading the production Oracle server.

weak spots / misconceptions:
- forgot bit->byte with Gbps (treated 1 Gbps as 1 GB/s)
- on review, divided by 10^6 when converting Mbps -> MB/s; wrote "Mb/s" for "MB/s"
- initially thought "SCT = schema only, DMS = data" applies to DW -> Redshift too
- 1 TB @ 1 Gbps: did 1000/1/8 instead of 1000/(1/8) -> fixed via sanity check (8000 s ~ 2.2 h,
  network beats a ~1-week Snowball round trip). Sanity-check: speed < 1 GB/s => time > GB count.

next: rule-of-thumb when network beats Snowball; unprompted recall of unit conversion again;
spaced review of CDC and why C/D are wrong.
```

## Session notes (2026-12-04, later)
- Integrative recap: unit math correct unprompted (-> skills 1,2 at 4/5).
- Said extraction agents extract "continuously": wrong, they do the one-time bulk; CDC = DMS.
- Forgot SCT loads S3 -> Redshift after Snowball import: re-test later.
- Mixed up B and C (thought B = Oracle on EC2). B = RDS Oracle + Site-to-Site VPN over the
  50 Mbps Internet -> too slow. Fixed with a hint.
- New case 5 TB MySQL -> Aurora MySQL @ 1 Gbps: time math right (~11 h, use network).
  First said SCT is needed; after hint understood homogeneous (no SCT) vs heterogeneous (SCT).
  Chose DMS for data + sync until cut-over (correct). Skill 5 stays 3 (needed hint).
- Edge case 20 TB @ 100 Mbps, 21-day deadline: math 18.5 days right, but first said "network OK"
  (ignored real throughput ~80%, sharing with business, no margin). With prompting: 18.5/0.8 =
  23.1 days -> Snowball. Did 18.5*1.2 first (fraction-division weak spot again).
  Skill 3 stays 3 until it can flag "too close to the deadline" unprompted.

## Next session
- Fresh exam-style question to test skills 3, 4, 5, 7 without hints.
- Re-test unprompted: what SCT does after the Snowball import (loads S3 -> Redshift).
- Re-test: homogeneous vs heterogeneous (when SCT is NOT needed).
- One more transfer-time calc with a percentage/fraction (e.g. 70% utilization).
