```
SOCRATIC-TUTOR STATE
topic: Private VPC-to-VPC connectivity (peering vs DX vs IPsec VPN vs transit VPC) + VPC Flow Logs for rejected traffic (exam 100069 Q44)
language: Vietnamese
target: 4/5
status: STOPPED by user ('du roi'). Options walked; recap and transfer not done. 5 Anki cards created.

skill map:
1. VPC peering: traffic path (AWS backbone, not Internet), non-transitive   2/5
2. Direct Connect: on-prem <-> AWS, not VPC <-> VPC                          3/5
3. IPsec / Site-to-Site VPN / transit VPC appliances: over the Internet      2/5
4. VPC Flow Logs (REJECT + source IP) vs AWS Config vs CloudTrail            3/5
5. Reading "denied requests": network-level vs API-level                    1/5
6. Ruling out Q44 options B, C, D (+ SAP-C03: Transit Gateway/PrivateLink)  3/5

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
- Diag Q1: knows DX = on-prem <-> AWS; unsure if DX can link VPCs; named
  peering and Transit Gateway as VPC-to-VPC options (right).
- Diag Q2: now says peering stays on AWS network, no Internet (right,
  contradicts exam-time belief).
- Diag Q3: Config = config change history, CloudTrail = who did what API
  call (right). Flow Logs vague ("logs into the VPC"); didn't say it records
  IP traffic metadata with ACCEPT/REJECT + source IP.
- Teach 2: said DX not needed "because VPCs are already connected" (imprecise);
  on probe: VPCs isolated by default, need peering/TGW (right). D ruled out.
- Teach 3: C violates "no public Internet" (right) but phrased as "C can't
  connect them" (imprecise: it connects, just over Internet). Devil's advocate
  on "encrypted = OK?" pending.
- Devil's advocate passed: encryption protects content if stolen, not the
  exposure; requirement is about the path.
- Logging: first said "all 4 options log the same" (missed B uses Config).
  On probe: B wrong because Config; pointed back to own earlier answer
  (Config = config history, CloudTrail = API calls) -> accepted. Still owes
  one unprompted check that denied requests are network-level (Flow Logs
  REJECT), not API-level.
- Option A: mapped peering -> no Internet, Flow Logs -> rejected + source IP,
  CloudWatch -> Security team (right, unprompted).
- Anki: 5 cards (peering path, DX endpoints, IPsec path, Flow Logs REJECT,
  peering non-transitive).
- Devil's advocate: non-transitive doesn't break A, need is hub-and-spoke only
  (right). Transfer asked (40 VPCs full mesh: n(n-1)/2 = 780 peerings -> TGW),
  user stopped before answering.

next (resume here):
- Spaced review: DX endpoints, peering path, Flow Logs vs Config vs CloudTrail
  (network-level denied requests).
- Unfinished: recap (unprompted) and transfer (full-mesh 40 VPCs -> count
  peerings, pick Transit Gateway).
```
