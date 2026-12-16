```
SOCRATIC-TUTOR STATE
topic: Private VPC-to-VPC connectivity (peering vs DX vs IPsec VPN vs transit VPC) + VPC Flow Logs for rejected traffic (exam 100069 Q44)
language: Vietnamese
target: 4/5
status: diagnostic in progress

skill map:
1. VPC peering: traffic path (AWS backbone, not Internet), non-transitive   ?/5
2. Direct Connect: on-prem <-> AWS, not VPC <-> VPC                          ?/5
3. IPsec / Site-to-Site VPN / transit VPC appliances: over the Internet      ?/5
4. VPC Flow Logs (REJECT + source IP) vs AWS Config vs CloudTrail            ?/5
5. Reading "denied requests": network-level vs API-level                    ?/5
6. Ruling out Q44 options B, C, D (+ SAP-C03: Transit Gateway/PrivateLink)  ?/5

covered:
- User answered Q44 wrong on the exam (picked D: Direct Connect; correct A).
- No deprecated services. Transit VPC (option B) is a legacy pattern,
  superseded by Transit Gateway.

weak spots / misconceptions:
- Ruled out C because "doesn't meet the denied-API logging" (wrong: C uses
  Flow Logs exactly like A; C's flaw is IPsec over the Internet).
- Ruled out B "same as C" (half: Config can't capture source IP; also VPN
  over Internet).
- Thinks VPC peering goes over the Internet (wrong).
- Thinks Direct Connect can link VPC to VPC (chose D).

next (resume here):
- Diagnostic Q1 asked: Direct Connect connects what to what.
- Then Q2-Q3 (peering path; Flow Logs vs Config vs CloudTrail), skill map,
  doc links, teach.
```
