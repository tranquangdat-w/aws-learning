# Socratic Tutor State — NAT instance & NAT gateway

Last saved: 2026-12-03

```
SOCRATIC-TUTOR STATE
topic: NAT instance vs NAT gateway in a multi-AZ VPC (SAA-style exam question)
language: Vietnamese
target: 4/5 on every subskill — REACHED, final assessment passed

skill map:
1. Public vs private subnet (routing)     4/5
2. NAT: purpose & traffic path            4/5
3. Route table pointing to NAT            4/5
4. NAT instance (traits, risks)           4/5
5. NAT gateway (traits, differences)      4/5
6. HA design: one NAT per AZ              4/5
7. Reading symptoms & ruling out distractors  4/5

covered:
- Public subnet = its route table has 0.0.0.0/0 -> IGW. Private subnet has no IGW route.
- Private subnet route: 0.0.0.0/0 -> NAT (NAT must sit in a PUBLIC subnet, else no path to IGW).
- One route table target per destination; routes don't fail over automatically.
- NAT instance = self-managed EC2: you detect/fix failures, patch OS, resize manually;
  bandwidth limited by instance size; a bigger instance is still a single point of failure.
- NAT gateway = AWS-managed, redundant INSIDE one AZ, auto-scales up to 100 Gbps.
- HA: one NAT gateway per AZ, private-X routes to nat-X, so the AZs stay independent.
  A single shared NAT GW: its AZ fails -> ALL AZs lose internet (0%).
- Original question: map loads ~50% -> a failed NAT instance in one of 2 AZs; fix = NAT Gateways.
  Distractors: NACL (also 50%, but NACLs don't change by themselves; app worked for weeks);
  overloaded NAT -> larger size (still a single box); provider's AZ (their AZs are random
  relative to ours, and calling a support hotline isn't an architecture fix).

weak spots / misconceptions:
- sometimes says "NAT gateway" when meaning "NAT instance": watch naming
- when listing reasons, forgot the AZ factor (2 NAT instances in the same AZ die together)

next: spaced review without hints (e.g. NAT instance source/destination check,
NAT GW cost vs one-per-AZ trade-off, egress-only IGW for IPv6).
```
