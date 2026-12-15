# Socratic Tutor State — CloudFormation DeletionPolicy (exam 100069 Q22)

Last saved: 2026-12-11

```
SOCRATIC-TUTOR STATE
topic: Voting app, CFN stack with S3 + RDS; stack deleted after competition to save costs; must back
       up RDS and S3 so data usable after stack deletion. MOST suitable?
       A = DeletionPolicy Retain on RDS and S3 (user picked, wrong); B = RDS Snapshot + S3 Retain (correct);
       C = RDS Snapshot + S3 replication; D = S3 Snapshot.
language: Vietnamese
target: 4/5 on every subskill
status: options walked; recap next

skill map:
1. Where DeletionPolicy lives (resource attribute, beside Type/Properties)   2/5
2. Values: Delete (default), Retain, Snapshot, RetainExceptOnCreate          3/5
3. Which resources support Snapshot (RDS, EBS, ElastiCache, Redshift...; not S3) 3/5
4. Cost: Retain keeps instance running vs Snapshot storage only               4/5
5. S3 bucket deletion: non-empty bucket fails to delete                       3/5
6. Ruling out Q22 options                                                     3/5

covered (diagnostic):
- Q1 default behaviour of RDS on stack delete: don't know.
- Q2 non-empty S3 bucket on stack delete: don't know.
- Q3 snapshot + delete instance: pay snapshot storage, cheaper (right).

covered (teaching):
- Taught attribute placement + values table. User read docs, corrected tutor: RDS DBInstance without
  DBClusterIdentifier (and DBCluster) default = Snapshot. Retain = resource keeps running + charges;
  Snapshot = pay snapshot storage only (right). User prefers working from pasted official docs.

- S3 not in Snapshot list -> D wrong (right). Default Delete on non-empty bucket fails; use Retain (right).

- C: source bucket default Delete fails when non-empty; extra bucket = extra cost/management vs Retain (right).

weak spots / misconceptions:
- Picked A (Retain both) - didn't weigh running-instance cost.

next (resume here):
1. Teach 1-2 generically (template snippet), then 3, 5, then walk Q22 options.
```
