# Learning Record 0004: Scalability and Elasticity

## Date

<!-- Fill in date -->

## What Was Learned

- Scalability = ability to grow capacity with demand
- Elasticity = ability to shrink capacity when demand drops
- High Availability = eliminating single points of failure via redundancy
- Best practice: deploy redundant EC2 instances across multiple AZs
- Auto Scaling Groups automatically add/remove instances based on demand
- AWS advantage: pay only for exact capacity needed, hour by hour

## Key Insight

The coffee shop metaphor clarifies the architecture: multiple workers (instances) across multiple counters (AZs) handle rush hours (scaling out) and slow periods (scaling in). Without redundancy, one failure stops everything. Without elasticity, you overpay for idle capacity.

## Questions / Areas for Follow-Up

- How do Elastic Load Balancers distribute traffic across instances?
- What metrics trigger Auto Scaling actions?
- How do you handle session state when scaling out?
- What is the difference between vertical and horizontal scaling?

## Related Lessons

- [Lesson 1: AWS Interaction Methods](../lessons/0001-aws-interaction-methods.html)
- [Lesson 2: Launching an EC2 Web Server](../lessons/0002-launch-ec2-web-server.html)
- [Lesson 3: EC2 Pricing Options](../lessons/0003-ec2-pricing-options.html)
- [Lesson 4: Scalability and Elasticity](../lessons/0004-scalability-elasticity.html)
