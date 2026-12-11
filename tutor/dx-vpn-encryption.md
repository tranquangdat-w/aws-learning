```
SOCRATIC-TUTOR STATE
topic: Encrypt traffic over Direct Connect (IPsec VPN over DX public VIF) — brokerage laptops -> private EC2
language: Vietnamese
target: 4/5
updated: 2026-12-12

question options (short):
A. new PRIVATE VIF + S2S VPN over the Internet + laptops connect to VPN
B. new PUBLIC VIF + S2S VPN over the Internet + laptops connect to VPN
C. new PUBLIC VIF + S2S VPN over the DX (BGP) + company network routes employee traffic to VPN
D. new PRIVATE VIF + S2S VPN over the DX (BGP) + company network routes employee traffic to VPN
(correct answer hidden until user reaches it)

skill map:
1. DX is not encrypted by default                          0/5
2. VIF types (private / public)                            3/5 (recall OK in diagnostic)
3. S2S VPN endpoints use public IPs                        1/5
4. VPN over DX: which VIF carries the IPsec tunnel         0/5
5. Internet vs DX path (consistent performance)            1/5
6. S2S VPN vs per-laptop VPN; ruling out options           2/5

covered:
- Diagnostic: didn't know whether DX encrypts. Recalled private VIF -> VPC, public VIF ->
  public regional services (S3, DynamoDB) correctly (fixed old DynamoDB misconception).
  Said VGW VPN endpoint has a private IP (wrong). Knew S2S VPN joins a network to the VPC,
  not individual laptops.

weak spots / misconceptions:
- Thinks the S2S VPN tunnel endpoint on AWS side uses a private IP (it is public).
  -> derived "public IP" via narrow questions (2026-12-12), prompted; RE-TEST unprompted.
- Taught: DX private != encrypted. User: attacker at DX location can read packets (ok);
  needed help naming confidentiality vs isolation.
- Public VIF needed for VPN over DX: answered public VIF + private VIF only reaches VPC
  private ranges (prompted for 2nd half).
- MISCONCEPTION: did not know "site-to-site VPN" itself = IPsec encryption; said A/B
  "not encrypted" and thought BGP does encryption. Explained directly after 3 misses
  (BGP = route exchange, IPsec = encryption). RE-TEST.
- Ruled out A/B correctly once pointed at "over the Internet" (performance lost).
- MISCONCEPTION: thinks the IPsec tunnel ends at EC2 / outer packet is addressed to EC2,
  so picks private VIF. Confused C/D letters. Explained tunnel encapsulation (envelope in
  envelope) directly after 3 misses. RE-TEST.
  -> user disliked analogy; re-explained with concrete IP/header diagram. User then stated
  unprompted: route to VPN endpoint public IP, not EC2 -> public VIF.
- Option walk (unprompted): all 4 encrypt (S2S VPN); A,B fail = Internet path, no DX perf;
  C correct; D private VIF can't carry S2S VPN. Missed: A/B "laptops connect to S2S VPN".

- A/B second flaw: S2S VPN joins networks via Customer Gateway, not laptops (per-laptop =
  AWS Client VPN) — user stated with one hint. User reached C and stated why A/B/D fail.
- User paused before recap (2026-12-12); asked for Anki cards.

skill map (2026-12-12, after session):
1. DX not encrypted                  2/5
2. VIF types                         3/5
3. S2S VPN endpoints = public IPs    2/5
4. VPN over DX -> public VIF         2/5
5. Internet vs DX performance        2/5
6. S2S VPN vs Client VPN; options    3/5

next (resume here):
1. Spaced review, no hints: what is the dst IP of the packet on the DX cable when using
   VPN over DX? Which VIF? Does BGP encrypt? Is DX encrypted?
2. Recap (step 5): user explains whole answer unprompted.
3. Transfer: variant — VPN over DX with Transit Gateway (Private IP VPN over private/transit
   VIF), or MACsec as alternative encryption on dedicated 10/100G DX.
```
