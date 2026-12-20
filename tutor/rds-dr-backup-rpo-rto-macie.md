```
SOCRATIC-TUTOR STATE
topic: DR for RDS MySQL: RPO via transaction logs, RTO vs Glacier retrieval, Macie vs Shield, Multi-AZ vs backup (exam 1 JBS Q62)
language: Vietnamese
target: 4/5
status: IN PROGRESS (post-exam review, informal; no formal diagnostic)

skill map:
1. RPO = log shipping interval, not full-backup interval (backup + replay)   3/5
2. Transaction log / binlog: what it is, can be shipped to S3; RDS PITR      2/5
3. RTO vs Glacier retrieval tiers (Expedited/Standard/Bulk) + cost          2/5
4. S3 storage classes for backups: min storage duration, retrieval fees     1/5
5. Macie (PII discovery) vs Shield (DDoS)                                    3/5
6. Storage Gateway = hybrid bridge, not a backup target for cloud-only       3/5
7. Multi-AZ (sync, same region, HA) vs backup/DR (logical corruption)        2/5
8. Ruling out Q62 options A, C, D                                            3/5

covered:
- User answered Q62 wrong on the exam (picked C: 15-min backups to Glacier;
  correct B: hourly backup to S3 + logs to S3 every 5 min + Macie).
- Outdated note: "Amazon Glacier" in old questions = archive with retrieval
  wait; today S3 Glacier Instant Retrieval exists (ms access, but 90-day
  minimum storage + per-GB retrieval fee -> bad fit for rotating backups).
- Taught: backup + log replay -> data loss <= log interval (5 min) -> RPO 15 met.
- Taught: transaction log = ordered record of committed changes (bank ledger
  analogy); MySQL binlog; self-managed: copy binlog files to S3 by job;
  RDS automated backups ship logs ~every 5 min (PITR).
- Taught: C fails on RTO (Glacier Standard 3-5 h) or cost (Expedited);
  RPO in C is fine; 15-min backups are wasteful.
- User ruled out D (Storage Gateway is for on-prem <-> AWS) and A (Shield is
  DDoS, not PII) unprompted.

weak spots / misconceptions:
- Asked "how does B meet RPO 15 min?" -> did not see that log interval, not
  backup interval, sets RPO.
- Did not know what a transaction log is.
- Exam-time: picked Glacier for frequent DR backups (RTO/cost of retrieval).
- Brought up Glacier Instant Retrieval (good instinct; didn't weigh 90-day
  minimum / retrieval fees).
- Said Storage Gateway is "not for storage" (imprecise: it stores, data lands
  in S3; point is it bridges on-prem, scenario is cloud-only). Missed that D
  also uses Shield.
- A: caught Shield but missed Multi-AZ flaw (Multi-AZ is synchronous, same
  region; replicates bad writes; HA, not backup).
- Multi-AZ check: said DELETE replicates synchronously to standby, so no
  recovery from it (right, prompted).
- Recovery check: forgot the name (PITR); described it as "backup every
  second" (imprecise: daily automated snapshot + logs ~5 min -> restore to
  any second). Also offered manual hourly S3 backup + 5-min logs (right idea,
  with hint).
- Thought PITR "restore to any second" meant RPO = 1 s; then reasoned RPO ~5 min
  (right, self-corrected). Taught RPO ladder: backup+logs ~5 min; cross-region
  read replica seconds; Aurora Global DB ~1 s; Multi-AZ ~0 (infra only).
- PITR target check: chose 09:59 because 10:15 already has the DELETE (right).
  Devil's advocate asked: orders written 10:00-10:20 lost if app cuts over
  to restored instance? (expect: copy deleted table back / merge instead).
- Devil's advocate answer: replay 10:00-10:20 logs on 09:59 copy (possible
  self-managed, skipping the DELETE; not via RDS PITR), else accept 20-min loss.
  Missed simpler path: keep prod live, copy the deleted table back from the
  restored instance. Told it.
- Log-every-30-min check: not met, RPO becomes 30 min (right, unprompted).
- RTO-24h check: answered about RTO 3 h instead ("Instant Retrieval meets it,
  but 90-day min storage costs"). Cost point right (unprompted). Conflated:
  C says archive Glacier, not Instant; didn't say RTO 24 h passes with Standard
  retrieval. Told: Flexible Retrieval also 90-day min, Deep Archive 180.
- Unanswered checks: bank ledger
  08:00/08:30 shipping, crash 08:25 -> restore to ~08:00; RTO 24 h -> C OK?;
  7-year monthly compliance backup -> Glacier Deep Archive.

next (resume here):
- Pending question (narrowed): RTO 24 h, Glacier Standard 3-5 h -> RTO met?
  (was: B vs C cost with
  Glacier Standard retrieval?
  (was: restore to latest or 09:59 -> answered 09:59,
  restores to a NEW instance; within ~5 min of now)
- Then: unanswered checks above, recap (unprompted), transfer.
```
