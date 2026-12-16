```
SOCRATIC-TUTOR STATE
topic: ALB deep health check overloading RDS -> ASG replacement loop; ElastiCache vs read replicas; Route 53 health checks (exam 100069 Q43)
language: Vietnamese
target: 4/5
status: options walked; recap question asked, NOT yet answered

skill map:
1. Deep vs shallow health check; ASG + ELB health check cascading failure    3/5
2. ALB target group health check protocols (HTTP/HTTPS only; NLB has TCP)    3/5
3. Route 53 health check + CloudWatch alarm as external/deep monitoring       2/5
4. ElastiCache to offload repetitive reads                                   3/5
5. RDS MySQL read replicas & endpoints (no single reader endpoint; Aurora
   has one; Multi-AZ instance standby not readable)                          2/5
6. Ruling out Q43 options A, B, D                                            3/5

covered:
- User answered Q43 wrong on the exam (picked A+C; correct C+E).
- Q43 stem was missing in the md ($2a ref), fixed 2026-12-16.
- Diagnostic: user explained root cause correctly unprompted; ruled out B
  (reboot = downtime, no fix) and D (ALB is L7, no TCP health check) correctly.
- Explained directly (on request): E splits shallow ALB check from deep
  Route 53 check; A fails (no single reader endpoint on RDS MySQL; doesn't
  break the health-check/DB coupling; overlaps C).

weak spots / misconceptions:
- Root cause seen only as "DB busy -> check fails"; did not mention the
  health-check queries themselves add DB load (instances x ALB nodes x interval).
- Thought E unreasonable; chose A because "it supports read replicas".
- Pick-TWO strategy: chose two options fixing the same thing (load) and none
  breaking the coupling.
- Failover transfer: said ElastiCache can't help because "EC2 is dead" (wrong
  causality), then "status reads from cache / DB overloaded" (misread). Fixed after
  narrower question: failover = unreachable, cache only fixes overload.
- Now says: ALB check -> endpoint without DB; Route 53 check -> alarm. Not yet
  stated what Route 53 checks (public URL of the deep page, end-to-end).
- Then said Route 53 -> dummy-item page (OK).
- Aurora variant: first said "needs many reader endpoints" (wrong: Aurora has one
  reader endpoint), corrected after narrower question. Then said A+C still fails
  because EC2s still get replaced under overload (right).

next (resume here):
- Recap asked (user explains whole Q43 unprompted). Then transfer.
- Spaced review: Aurora vs RDS MySQL reader endpoint (missed once).
- Then walk options, recap, transfer (e.g. NLB TCP check; Aurora reader endpoint).
- Teaching note: option A also fails because RDS MySQL (non-Aurora) has no
  single reader endpoint, and stem says Multi-AZ *instance*, not cluster.
```
