# Socratic Tutor State — Multi-region ALBs behind an apex domain (Global Accelerator)

Last saved: 2026-12-10

```
SOCRATIC-TUTOR STATE
topic: Crypto trading app, EKS in US + Europe, DynamoDB Global Tables, several public ALBs, S3 MRAP;
       network team manages public DNS internally, wants app on an apex domain. MOST operationally
       efficient?
       Options: A = Transit Gateway multicast domain -> ALBs, Route 53 record on TGW "static IP";
       B = Global Accelerator endpoint groups -> ALBs, Route 53 public ALIAS record -> accelerator DNS;
       C = Transit Gateway -> ALBs, Route 53 CNAME -> TGW DNS name;
       D = Global Accelerator, Route 53 Resolver INBOUND endpoint "points domain to accelerator CNAME".
       Correct = B (not yet confirmed to user; user picked B on "feeling").
       Outdated-service check: none retired; DynamoDB Global Tables 2017.11.29 is legacy (use 2019.11.21).
language: Vietnamese
target: 4/5 on every subskill
status: PAUSED by user. A, C, D ruled out by user; pending justification of B

skill map:
1. Global Accelerator (anycast static IPs, edge, endpoint groups, failover)   3/5
2. Transit Gateway purpose (VPC/VPN hub, multicast; no public ingress)        3/5
3. Apex domain: Alias vs CNAME                                                4/5  (from s3-static-website topic)
4. Route 53 Resolver inbound/outbound endpoints (hybrid DNS)                  3/5
5. Multi-region traffic options (GA vs Route 53 latency/failover vs CF)       1/5
6. Reading distractors / "operationally efficient"                            3/5

covered (diagnostic):
- First pick: A out (TGW connects VPCs, not traffic ingress), B "feels right", C same as A,
  D "CNAME isn't for pointing to accelerator" (real flaw: Resolver inbound endpoint is for hybrid
  DNS queries into VPC, not public records; plus CNAME at apex).
- Q1 GA: "nearest to user's IP by default, else our config" (partial; no anycast/edge/backbone/
  health-check failover).
- Q2 TGW: hub to connect VPCs (right); unsure about public static IP; doesn't know multicast.
- Q3 Resolver inbound endpoint: doesn't know.
- Q4 apex: no CNAME; use A/AAAA or Alias (right).

covered (teaching):
- GA taught generically (after user objected to question-specific framing): 2 anycast IPs, edge,
  backbone, listener, endpoint groups (traffic dial), endpoints ALB/NLB/EC2/EIP (weight), health
  check failover changes backend, not user IP. User: DNS failover waits for client TTL cache; GA
  keeps the same static IPs so failover is immediate (right).

- TGW taught generically (router hub for VPC/VPN/DX/peering, no public IP/DNS, multicast internal).
  User: TGW can't be app entry point -> A and C trigger nothing (right; slips: said "D" for C,
  "AWS has no static IP" meaning TGW). C also invalid: CNAME at apex (right).
- Clarified: only the CNAME's record NAME can't be apex; its target can be anything.
- Resolver taught generically (VPC resolver CIDR+2, inbound = on-prem asks VPC, outbound = VPC
  forwards to on-prem; hybrid private DNS only). User: on-prem -> private zone = inbound (right);
  D fails: Internet users can't query inbound endpoint ("?" hesitant) + CNAME at apex (right).

- Session 2 (2026-12-11): user had forgotten inbound/outbound; re-taught (direction of DNS query
  seen from VPC; outbound needs forwarding rule). User: VPC -> on-prem corp.local = outbound +
  forwarding rule (right).

- Justified B: apex -> Alias to accelerator DNS (right); multi-region -> endpoint groups -> ALBs
  (partial, no per-region/failover); op-efficiency first answered as "connects many regions"
  (wrong), then right: Route 53 latency records need one edit per ALB change; GA = one DNS
  record, GA handles routing.

weak spots / misconceptions:
- Resolver inbound vs Internet users: answered with hesitation, re-check.
- Has not yet justified B beyond "feeling".

user preferences (this session):
- Docs links AFTER diagnostic, before teaching (added to AGENTS.md).
- Flag deprecated/closed services in questions (added to AGENTS.md).
- Explain concepts generically first, then apply to the question (added to AGENTS.md + memory).

next (resume here):
1. Spaced review later: Resolver (forgot once), TGW no public ingress.
2. Pending question: justify B against 3 requirements (multi-region US+EU -> GA endpoint groups;
   apex -> Route 53 Alias to accelerator DNS; MOST operationally efficient -> managed, no TGW/VPN/
   Resolver plumbing). Devil's advocate: "network team manages public DNS internally" -> GA static
   IPs usable as A records in their own DNS.
3. Then subskill 5 (GA vs Route 53 latency/failover vs CloudFront), recap, transfer.
```
