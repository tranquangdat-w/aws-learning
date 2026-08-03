# Learning Record 0010: Choosing AWS Regions

## Date

<!-- Fill in date -->

## What Was Learned

- AWS Regions are isolated from each other; no data moves between Regions without explicit permission
- Data stored in a Region is subject to the laws and statutes of the country where the Region lives
- Four factors for choosing a Region: compliance, proximity, feature availability, and pricing
- Compliance comes first — if regulations dictate a Region (e.g., data must stay in the UK → London), no other factor matters
- Proximity reduces latency; run close to your customer base (e.g., Singapore customers → Singapore Region)
- Feature availability varies because AWS rolls out new features to Regions over time
- Pricing differs between Regions due to local tax structure and energy costs
- AWS pricing is transparent and granular

## Key Insight

The choice of Region is a business decision, not just a technical one. Compliance is the gatekeeper: it can overrule everything else. Only when no regulation dictates the location do proximity, feature availability, and pricing come into play.

## Questions / Areas for Follow-Up

- What is the difference between a Region and an Availability Zone?
- Which AWS Regions exist today and how are they named?
- How do you check which services are available in a given Region?
- How does Region isolation work technically (VPC, IAM permissions)?
- What happens if you need both low latency and strict data residency?

## Related Lessons

- [Lesson 9: AWS Global Infrastructure](../lessons/0009-aws-global-infrastructure.html)
- [Lesson 8: Messaging and Queuing](../lessons/0008-messaging-and-queuing.html)
- [Lesson 1: AWS Interaction Methods](../lessons/0001-aws-interaction-methods.html)
