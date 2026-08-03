# Learning Record 0011: Availability Zones and High Availability

## Date

<!-- Fill in date -->

## What Was Learned

- High availability = resources remain accessible and operational even when an outage hits one location
- Redundant architectures provide backup infrastructure you can switch to seamlessly
- Multi-AZ: deploy across Availability Zones within a Region; automatic failover to backup AZ if one fails
- Multi-AZ benefits: quicker disaster recovery, better business continuity, lower latency, compliance
- Multi-Region: deploy across Regions and fail over when an entire Region has an outage
- High availability vs agility vs elasticity: HA = continuous operation, agility = rapid adaptation, elasticity = automatic scaling with demand
- Edge locations are separate from Regions, part of the Amazon Global Edge Network, placed for low latency
- Amazon CloudFront is a CDN that serves content (images, video, APIs) from edge locations close to users
- Amazon Route 53 is a DNS service that converts human-readable URLs to machine-readable IP addresses
- AWS Outposts runs AWS services on-premises for maximum speed

## Key Insight

There are two axes of infrastructure planning: redundancy (Regions and AZs keep you up) and locality (edge locations keep you fast). Build redundancy for uptime, then use edge services for delivery speed. Multi-ball pinball gets easier with a strategy and practice.

## Questions / Areas for Follow-Up

- How many Availability Zones does a typical Region have?
- How does an Elastic Load Balancer distribute across AZs?
- How do you keep data in sync across Regions for multi-Region failover?
- When would Outposts be preferred over a Region plus CloudFront?
- How does Route 53 routing policy (latency, failover) work?

## Related Lessons

- [Lesson 9: AWS Global Infrastructure](../lessons/0009-aws-global-infrastructure.html)
- [Lesson 10: Choosing AWS Regions](../lessons/0010-choosing-aws-regions.html)
- [Lesson 6: Elastic Load Balancing](../lessons/0006-elastic-load-balancing.html)
- [Lesson 7: CloudWatch and Auto Scaling](../lessons/0007-cloudwatch-autoscaling.html)
