```
SOCRATIC-TUTOR STATE
topic: Hybrid containers on-prem + Fargate: ECS Anywhere vs EKS Anywhere vs Outposts (exam 100069 Q36)
language: Vietnamese
target: 4/5
status: STOPPED by user after recap (D only; A/B/C recap skipped). 6 Anki cards created.

skill map:
1. AWS Outposts: whose hardware, capex model, what runs on it (no Fargate)   2/5
2. ECS Anywhere: on-prem external instances in the SAME ECS cluster         2/5
3. EKS Anywhere: separate self-managed cluster on-prem (vs EKS Hybrid Nodes) 2/5
4. ECS vs EKS + Fargate: "consistent tooling/API" with existing prod        2/5
5. Reading requirement keywords (same cluster, existing capital investment)  2/5
6. Ruling out Q36 options A, B, C                                            3/5

covered:
- User answered Q36 wrong on the exam (picked C: Outposts + EKS Anywhere; correct D).
- No deprecated services in the question.

- Teach 1: 50 servers kept but not reused; on probe: workloads run on the Outposts rack, a new
  spend -> doesn't leverage existing capex (right after 1 probe).

- Teach 2: moving on-prem -> Fargate: first said 'rewrite task def with EXTERNAL' (wrong);
  on probe: just change launch type to FARGATE (right).

- Teach 3 / option A: EKS Anywhere on-prem + EKS on Fargate = two separate places, not same
  cluster (right).

- Option B: first argued Outposts = not on-prem/AWS split (wrong; Outposts IS on-prem). Then
  'Outposts workloads don't run in AWS' (true, location isn't the flaw). Explained directly:
  flaw = new rented hardware, existing servers idle, contradicts 'existing capital investments'.
  User restated: redundant to rent AWS rack when you already own hardware (right, after told).

- Option C: Outposts redundant with owned servers (right) + on probe: EKS Anywhere on-prem and
  Fargate are 2 separate clusters (right).

- Recap D (unprompted): on-prem joins the AWS cluster, uses both resources, saves cost (right);
  'easy migration' and 'consistent tooling' stated without the reason (same task def, only
  launch type changes; same ECS API). Didn't cover A/B/C yet.

- Recap D gap filled on probe: same task def + same ECS API. User ended review ('du roi').

weak spots / misconceptions:
- Didn't connect 'leverages existing capital investments' to ruling out Outposts until told.
- Diag Q1: doesn't know what Outposts is.
- Diag Q2: doesn't know ECS Anywhere.
- Diag Q3: Fargate = serverless place where ECS/EKS run containers (right). ECS 'manages' vs
  EKS 'orchestrates' (vague: both are orchestrators; ECS = AWS-native, EKS = managed Kubernetes).
  EKS Anywhere assumed 0 (doesn't know the Anywhere family).

next (resume here):
- Diagnostic done. Teaching Outposts first, then ECS Anywhere, EKS Anywhere, options.
- Then diagnostic Q2-Q5 (ECS Anywhere same-cluster, EKS Anywhere separate cluster,
  Fargate on Outposts?, ECS vs EKS tooling), skill map, doc links, teach.
- Transfer idea: EKS Hybrid Nodes (on-prem nodes join an in-region EKS cluster).
```
