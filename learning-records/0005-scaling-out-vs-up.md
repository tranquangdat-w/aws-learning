# Learning Record 0005: Scaling Out vs Scaling Up

## Date

<!-- Fill in date -->

## What Was Learned

- Scale out (horizontal scaling) = add more instances to work in parallel
- Scale up (vertical scaling) = add more power to a single instance
- Scale out is preferred in AWS for fault tolerance and near-unlimited growth
- Scale up has limits and usually requires downtime
- Different application tiers (front end, back end) should scale independently
- EC2 Auto Scaling automatically adds/removes instances based on demand
- Amazon CloudWatch collects metrics that trigger scaling actions
- Coffee shop metaphor: more cashiers for front end, more baristas for back end

## Key Insight

Scaling each tier independently prevents over-provisioning. A bottleneck at the front counter does not mean the kitchen needs more workers — and vice versa. Auto Scaling plus CloudWatch makes this dynamic and automatic, ensuring you pay only for the capacity you actually need at any moment.

## Questions / Areas for Follow-Up

- What are the exact CloudWatch metrics that trigger Auto Scaling?
- How do you configure scaling policies (step scaling vs target tracking)?
- What is the difference between launch templates and launch configurations?
- How does an Elastic Load Balancer distribute traffic during scale events?

## Related Lessons

- [Lesson 1: AWS Interaction Methods](../lessons/0001-aws-interaction-methods.html)
- [Lesson 2: Launching an EC2 Web Server](../lessons/0002-launch-ec2-web-server.html)
- [Lesson 3: EC2 Pricing Options](../lessons/0003-ec2-pricing-options.html)
- [Lesson 4: Scalability and Elasticity](../lessons/0004-scalability-elasticity.html)
- [Lesson 5: Scaling Out vs Scaling Up](../lessons/0005-scaling-out-vs-up.html)
