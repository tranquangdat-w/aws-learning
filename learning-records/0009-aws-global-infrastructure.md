# Learning Record 0009: AWS Global Infrastructure

## Date

<!-- Fill in date -->

## What Was Learned

- AWS Regions are where infrastructure runs; choosing them is like choosing shop locations
- Factors for selecting a Region: local demand/latency, regulations/compliance, cost, service availability
- Edge locations cache frequently accessed content (images, videos, assets) for fast, localized delivery
- Edge locations serve popular content quickly, like a coffee cart serving the best-sellers at a farmers market
- Amazon CloudFront is the AWS CDN that operates on edge locations
- Infrastructure as code (IaC) defines infrastructure in templates instead of manual setup
- AWS CloudFormation deploys and manages resources from those templates
- IaC ensures consistent, repeatable deployments across environments — like standardized recipes for every shop

## Key Insight

AWS's global infrastructure maps to the coffee shop expansion: Regions = where you choose to open shops (based on customers, laws, and cost), edge locations = lightweight coffee carts that serve popular items fast, and CloudFormation = standard recipes plus programmable machines that make a cappuccino in Stockholm taste just like one in Seattle.

## Questions / Areas for Follow-Up

- What is the difference between a Region and an Availability Zone?
- How does CloudFront decide which edge location serves a user?
- What does a CloudFormation template actually look like?
- How many Regions are there and how do you pick between them?
- How does data residency / compliance affect Region choice?

## Related Lessons

- [Lesson 1: AWS Interaction Methods](../lessons/0001-aws-interaction-methods.html)
- [Lesson 2: Launching an EC2 Web Server](../lessons/0002-launch-ec2-web-server.html)
- [Lesson 3: EC2 Pricing Options](../lessons/0003-ec2-pricing-options.html)
- [Lesson 4: Scalability and Elasticity](../lessons/0004-scalability-elasticity.html)
- [Lesson 5: Scaling Out vs Scaling Up](../lessons/0005-scaling-out-vs-up.html)
- [Lesson 6: Elastic Load Balancing](../lessons/0006-elastic-load-balancing.html)
- [Lesson 7: CloudWatch and Auto Scaling](../lessons/0007-cloudwatch-autoscaling.html)
- [Lesson 8: Messaging and Queuing](../lessons/0008-messaging-and-queuing.html)
