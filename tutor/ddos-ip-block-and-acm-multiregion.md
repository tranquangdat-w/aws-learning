# Socratic Tutor State — Block attacker IP + L3/4 DDoS; ACM certs for multi-region ALB

Last saved: 2026-12-07 (session 1)

```
SOCRATIC-TUTOR STATE
topic: (1) port scan from one IP + L3/L4 DDoS protection (answer: NACL deny + Shield Advanced)
       (2) multi-region ALB HTTPS certs (answer: ACM in each region)
language: Vietnamese
target: 4/5 on every subskill
parked: DDoS question not closed. User has not yet restated the full answer unprompted
  (pick B + why A, C, D fail). Resume here.

skill map:
1. NACL vs Security Group (deny capability)          2/5 (said SG can deny; fixed with scaffolding)
2. Shield vs GuardDuty vs WAF (layer / detect vs block) 3/5
3. Macie / Route 53 / Config roles                    3/5
4. ACM is regional; KMS does not issue certs           4/5 (closed question, picked D, flaw of B)
5. CloudFront cert must be in us-east-1                3/5 (transfer variant ok)

covered:
- NACL can DENY a specific IP at the subnet edge; Shield Advanced = L3/L4 DDoS.
- GuardDuty only detects; Patch Manager only patches; Windows Firewall is per-instance + OS-specific.
- WAF = L7; Config = config tracking; Macie = PII in S3; Route 53 cannot block a source IP.
- ACM cert usable only in its own region; one cert -> many ALB/NLB/API GW in that region;
  ALB holds many certs via SNI. CloudFront reads certs only from us-east-1.
- Anki cards created: ACM regional for ALB, CloudFront us-east-1, one cert many resources.

weak spots / misconceptions:
- thought Security Groups can have a "deny" rule (they are allow-only, implicit deny).
- mixed up option letters across two questions ("D is correct" meant the ACM question).
- reason for CloudFront us-east-1 given as "AWS requires it" (control plane is in us-east-1).

next: spaced review of SG allow-only; finish DDoS question recap.
```
