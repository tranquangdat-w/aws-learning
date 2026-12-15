```
SOCRATIC-TUTOR STATE
topic: Hybrid containers on-prem + Fargate: ECS Anywhere vs EKS Anywhere vs Outposts (exam 100069 Q36)
language: Vietnamese
target: 4/5
status: diagnostic in progress

skill map:
1. AWS Outposts: whose hardware, capex model, what runs on it (no Fargate)   ?/5
2. ECS Anywhere: on-prem external instances in the SAME ECS cluster         ?/5
3. EKS Anywhere: separate self-managed cluster on-prem (vs EKS Hybrid Nodes) ?/5
4. ECS vs EKS + Fargate: "consistent tooling/API" with existing prod        ?/5
5. Reading requirement keywords (same cluster, existing capital investment)  ?/5
6. Ruling out Q36 options A, B, C                                            ?/5

covered:
- User answered Q36 wrong on the exam (picked C: Outposts + EKS Anywhere; correct D).
- No deprecated services in the question.

weak spots / misconceptions:
- (diagnostic pending)

next (resume here):
- Diagnostic Q1 asked, NOT yet answered: "Outposts: whose hardware, how is it
  paid, does it reuse servers the company already bought?" Re-ask it first.
- Then diagnostic Q2-Q5 (ECS Anywhere same-cluster, EKS Anywhere separate cluster,
  Fargate on Outposts?, ECS vs EKS tooling), skill map, doc links, teach.
- Transfer idea: EKS Hybrid Nodes (on-prem nodes join an in-region EKS cluster).
```
