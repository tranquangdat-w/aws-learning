# Learning Record 0003: EC2 Pricing Options

## Date

<!-- Fill in date -->

## What Was Learned

- EC2 has five pricing models: On-Demand, Savings Plans, Reserved Instances, Spot Instances, Dedicated Hosts
- On-Demand: pay per hour/second, no commitment, best for testing
- Savings Plans: commit to $/hr for 1–3 years, up to 72% savings, flexible across configs
- Reserved Instances: commit to 1–3 years, up to 75% savings, three payment options (all/partial/no upfront)
- Spot Instances: up to 90% savings, but AWS can reclaim with 2-minute warning
- Dedicated Hosts: physical server isolation for compliance and licensing (Windows, SQL Server)

## Key Insight

Pricing strategy should evolve with workload maturity: start On-Demand to measure, then lock in savings for predictable compute. Spot is a powerful cost-cutter for fault-tolerant work, but never for critical real-time services.

## Questions / Areas for Follow-Up

- How do you calculate the break-even point between Reserved Instances and Savings Plans?
- What happens to data when a Spot Instance is reclaimed?
- Can you combine multiple pricing models in a single architecture?

## Related Lessons

- [Lesson 1: AWS Interaction Methods](../lessons/0001-aws-interaction-methods.html)
- [Lesson 2: Launching an EC2 Web Server](../lessons/0002-launch-ec2-web-server.html)
- [Lesson 3: EC2 Pricing Options](../lessons/0003-ec2-pricing-options.html)
