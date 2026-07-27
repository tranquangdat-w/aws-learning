# Learning Record 0006: Elastic Load Balancing

## Date

<!-- Fill in date -->

## What Was Learned

- Auto Scaling solves capacity — but creates a traffic distribution problem
- Without ELB: customers gravitate to one instance while others sit idle
- The "host" metaphor: ELB stands at the entrance and directs each request to the best line
- ELB vs self-managed: ELB handles maintenance, patching, failover — configure once
- "Elastic" means ELB scales itself up/down with traffic, no extra hourly cost
- ELB handles both internal (VPC) and external (internet) traffic
- ELB decouples application tiers: frontend uses a single URL, backend scales independently
- Routing strategy: least outstanding requests for even distribution
- New backend flow: spins up → tells ELB "ready" → receives traffic — frontend unaware
- Three types: ALB (Layer 7, default), NLB (Layer 4, performance), CLB (legacy)
- Health checks ensure traffic only goes to healthy instances
- ELB is Regional — single URL spanning multiple AZs

## Key Insight

ELB is not just about distributing traffic. It is about decoupling tiers so each can scale independently. Without ELB, every frontend must track every backend — a communications nightmare that grows exponentially with instance count. With ELB, the frontend talks to one URL and the backend handles registration behind the scenes. This is the architectural pattern that makes microservices and horizontal scaling practical at any scale.

## Questions / Areas for Follow-Up

- How do you configure sticky sessions (session affinity) on an ALB?
- What is connection draining and how long should it be?
- How does SSL/TLS termination work on an ALB?
- How does cross-zone load balancing affect latency and cost?
- When would you use an internal ALB vs an internet-facing ALB?

## Related Lessons

- [Lesson 4: Scalability and Elasticity](../lessons/0004-scalability-elasticity.html)
- [Lesson 5: Scaling Out vs Scaling Up](../lessons/0005-scaling-out-vs-up.html)
- [Lesson 6: Elastic Load Balancing](../lessons/0006-elastic-load-balancing.html)
