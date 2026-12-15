```
SOCRATIC-TUTOR STATE
topic: Q35 media migration - Storage Gateway types + Rekognition face search (SAP-C03 scope)
language: Vietnamese
target: 4/5 each; user answers Q35 unprompted and rules out B, C, D
status: transfer done; Q35 done (user picked + ruled out unprompted). Anki next

skill map:
1. Storage Gateway types: S3 File vs Tape vs Volume (what on-prem sees, where data lands)  2/5
2. Tape Gateway = archive (VTL -> S3/Glacier), data not readable as files by other services 3/5
3. Rekognition collections + face search on stored video in S3 vs streaming video           3/5
4. Kinesis Video Streams: for live device streams, not migrating a file library              4/5
5. Reading "least ongoing overhead" + "minimal disruption"                                   4/5
6. Ruling out B, C, D                                                                        4/5

covered:
- Q35 submitted A (correct) but user unsure why. Ruled out C unprompted: EC2 + open-source
  face tool = ongoing overhead vs managed Rekognition (right).
- Services checked: S3 File Gateway, Tape Gateway, KVS, Rekognition all available.
  (Amazon FSx File Gateway is closed to new customers - not used in this question.)

- Recap (unprompted): A flow right (File GW -> S3, collection of face vectors, Lambda calls
  Rekognition on S3 files, metadata back to MAM). B: KVS for streams (right). C: gave Snowball
  one-shot/disruption, not the main flaw (EC2 + open-source = overhead, said earlier). D: tape
  unfit for file access + no real-time (right).

- Transfer: Veeam + physical tape, 10y retention, rare restore -> Tape Gateway, cheap archive,
  little access (right). Didn't mention backup software sees a virtual tape library (no change).

weak spots / misconceptions:
- Doesn't know why B and D fail.
- Said File Gateway files are stored in EBS (wrong: each file = an S3 object; the gateway only
  keeps a local cache on-prem). On probe: corrected to S3; 50 TB ends in S3 (right).
- Diag Q1: doesn't know File Gateway or Tape Gateway at all.
- Diag Q2: faces stored in S3 then Rekognition searches videos one by one; missed that faces are
  indexed into a Rekognition collection (server-side) first.
- Diag Q3: KVS = live continuous streams (cameras), not for moving a file library (right).

next (resume here):
1. Diagnostic: Q1 File vs Tape gateway (what the app sees on-prem, where files land);
   Q2 can Rekognition read from tape/Glacier; Q3 what KVS is for; then links + teach.
```
