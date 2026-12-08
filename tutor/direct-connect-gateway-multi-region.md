# Socratic Tutor State — Direct Connect Gateway: on-prem to VPCs in many regions

Last saved: 2026-12-08

```
SOCRATIC-TUTOR STATE
topic: Government agency, VPCs in many US regions + on-prem DC office; private dedicated
       network per region, predictable performance, low management overhead (SAA/SAP question)
language: Vietnamese
target: 4/5 on every subskill
status: NOT done — options walked; unprompted full recap A-D still pending

question options:
A. Transit Gateway hub-and-spoke per region + Site-to-Site VPN to on-prem
B. Inter-region VPC peering
C. LAG at one DX endpoint + DX Gateway + VGW per VPC + PUBLIC VIF to DX Gateway
D. DX Gateway + VGW per VPC + PRIVATE VIF per DX connection to the DX Gateway   <- correct
(user reached D through the walk-through; has not stated it in a recap yet)

skill map:
1. Direct Connect vs VPN (path, predictability)            4/5 (independent)
2. DX virtual interfaces (private / public / transit VIF)  3/5
3. Direct Connect Gateway (multi-region)                   3/5
4. Site-to-Site VPN + Transit Gateway                      3/5
5. VPC peering (inter-region, non-transitive)              4/5 (independent)
6. LAG                                                     3/5
7. Exam technique: ruling out wrong options                3/5

covered:
- Diagnostic: VPN goes over the internet, DX is a private dedicated line (did not mention
  predictability). Peering is non-transitive: on-prem -> VPC-A -> VPC-B not possible.
- Does not know private vs public VIF (diagnostic). Didn't know DX Gateway or LAG.
- Taught VIF table (private -> VPC via VGW, private IPs; public -> AWS public endpoints, not
  VPC; transit -> TGW). User: EC2 10.0.1.5 needs private VIF (correct).
- Taught DX Gateway (global; 1 private VIF -> VGWs of VPCs in many regions; on-prem<->VPC only,
  not VPC<->VPC). New VPC: no new cable/VIF needed (correct); needs VGW attach + associate.
  VPC with only IGW, no VGW -> unreachable over DX (correct; reason was "associate with VPC").
- User asked: VGW (explained: VPC-side gateway for VPN/DX, 1 per VPC, route propagation);
  without DXGW private VIF -> VGW directly, same region (user derived this themselves).
  DXGW non-transitive (user asked); question's "inter-region VPC access" = central office -> VPCs.
- DX location = colocation facility, cross-connect to AWS router. LAG = bundle of same-speed
  connections at ONE DX location; location outage kills all (user correct). LAG = bandwidth +
  single-link redundancy, not location HA; real HA = DX at 2+ DX locations.
- VPN: shared internet -> congestion, unpredictable bandwidth/latency, not "dedicated" (correct).
- TGW = regional hub for VPCs/VPN/DX; the flaw in A is the VPN leg, not TGW.
- Options walked: A (VPN to on-prem: not dedicated, unpredictable), B (peering is VPC<->VPC
  only, no on-prem path, non-transitive), C (public VIF can't reach VPC and can't attach to
  DXGW; LAG at a single DX endpoint = SPOF), D correct (private VIF per DX connection to DXGW,
  connections can sit at different DX locations).

weak spots / misconceptions:
- Said "create a private VIF" for a new VPC right after saying no new VIF was needed; fixed
  with a narrow question (VGW). RE-TEST DXGW wiring without hints.
- Says "associate DXGW with the VPC" — it associates with the VGW.
- Called DynamoDB a private VPC resource; it is a public-endpoint service like S3 (reachable
  via public VIF).
- First blamed "office loses power" for C's HA problem (affects every option); corrected to the
  single DX location. RE-TEST.
- Vocabulary gaps surfaced mid-lesson: DXGW abbreviation, VGW, DX location. Define terms before use.

next (resume here):
1. Spaced review, no hints: how is a new VPC in a new region wired to the existing DXGW?
   (VGW attach + associate, no new VIF/cable). What does LAG protect against, and what not?
2. Full unprompted recap of the question (requirements, why D, why A/B/C each fail).
3. Transfer: VPC<->VPC traffic also required + on-prem -> Transit Gateway + transit VIF +
   DXGW; or the cost-sensitive / temporary case -> VPN as backup to DX.
```
