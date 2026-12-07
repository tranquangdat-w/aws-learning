# Socratic Tutor State — What is Amazon Route 53? (overview section)

Last saved: 2026-12-07 (end of session 1)

```
SOCRATIC-TUTOR STATE
topic: Route 53 "What is Amazon Route 53?" section and its subsections
source: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/Welcome.html
language: Vietnamese
target: 4/5 on every subskill
parked: Route 53 private hosted zone cross-account question (Account A zone, Account B VPC,
  db.turotialsdojo.com not resolvable). User already reasoned: VPC B is not associated with the
  zone. Open question: what each account must do, and in which order. Resume after skills 5-6.

skill map:
1. Three main functions (registration, DNS routing, health check)   1/5
2. How domain registration works (registrar/registry/name servers)  3/5
3. DNS resolution chain (how traffic reaches the site)              3/5
4. Health checks                                                    3/5 (formula recalled unprompted)
5. Concepts (hosted zone, record types, alias, TTL, routing policy) 3/5 (TTL+alias ok; routing policies not yet)
6. Other features (VPC Resolver, endpoints, DNS Firewall, Traffic Flow, Profiles)  1/5 (started)
7. Access, IAM, pricing                                             0/5

covered:
- DNS = name -> IP; the browser needs the IP before it can send a request.
- Registrar (where you buy/renew), registry (e.g. Verisign for .com, stores which name servers
  are authoritative), DNS service (holds the records). A hosted zone gets 4 Route 53 name servers.
- Domain bought at GoDaddy + DNS on Route 53: at GoDaddy, set the domain's name servers to the
  4 Route 53 NS. Registration and DNS hosting are separate; NS delegation links them.
- To move DNS to Cloudflare while keeping registration on Route 53: edit name servers under
  Route 53 "Registered domains", not the NS record inside the hosted zone (the registry never
  reads that).
- TTL = Time To Live: how long a resolver caches an answer. Changing IP: lower TTL at least
  one old-TTL period BEFORE the change (resolvers keep the old TTL), then change, then raise.
  TTL 0 is a bad idea (every query hits Route 53: slower, more cost).

weak spots / misconceptions:
- first thought "point the domain to the server IP in Route 53" is the missing step (confused
  records with delegation); needed the direct answer after 3 tries.
- said "configure the registry": you edit via the registrar, never the registry directly.
- resolution chain: twice mixed buying-entities (registrar) into lookup; fixed after an entity
  table (buying: registrar, registry / lookup: resolver, root, TLD, authoritative NS). Then
  matched all 5 entities correctly and explained "forgot to change NS -> TLD points to GoDaddy".
- user asked for a review: did not grasp "name server" as a concept. Explained: name server =
  server that ANSWERS about domains from data it owns; 3 tiers (root, TLD, authoritative);
  resolver only asks on someone's behalf + caches. User then correctly said: setting NS at the
  registrar means "to find example.com, ask ns-123.awsdns-45.com".

- session 2: review (a) needed 3 nudges; once said "root server of GoDaddy" (thought root is
  per-provider). Fixed: root is global, only knows TLDs; TLD holds NS list -> step #3 wrong.

- session 2 health checks: failover time ~= interval x threshold + TTL (built with scaffolding,
  could not state it unprompted). Tradeoffs: low TTL -> more queries/cost; low interval -> more
  load on app server + fast-check fee; low threshold -> false alarms/flapping.
  Misconceptions fixed: said threshold "3 seconds" (it's a count); mixed checker calls with user
  calls; thought health checker targets "the domain" (it hits the endpoint IP directly) and that
  name servers get queries from TLD (they get them from resolvers).

- health checker hits a fixed endpoint, not DNS (else after failover it would only check the
  standby and never see primary recover -> no failback). User challenged "then what is TTL for?"
  -> clarified two paths: checker (no DNS) vs users (DNS + TTL cache).
- 3 HC types: endpoint / calculated (parent over children of any type, rule >= N healthy) /
  CloudWatch alarm (for private resources: checkers are on the public internet). User picked
  CW alarm for a private DB unprompted; first thought calculated = only endpoint children.

- zone apex = naked domain; has auto NS + SOA. SOA = zone's "birth certificate"; exam only needs:
  auto-created, lives at apex, last field = negative-cache TTL (NXDOMAIN caching).
- CNAME can't be at apex (can't coexist with NS/SOA). A record needs fixed IP (ALB has none).
  Alias (Route 53 extension, type A/AAAA): targets AWS resources, works at apex, free queries to
  AWS targets, returns IP directly, no own TTL. User got apex point after hint.
  Misconception: thought CNAME can't follow dynamic IPs (it can: resolver chases the chain).

- routing policies: table taught; user picked geolocation over latency for GDPR correctly, then
  asked to skip the rest ("already understand"). NOT verified: geolocation default record
  (unmatched location -> no answer), weighted/multivalue details. Skill 5 stays 3/5.

- public vs private hosted zone taught (private: only associated VPCs, answered by VPC+2
  resolver, TLD doesn't know it, split-horizon, needs enableDnsSupport/Hostnames).
  Misconception: "VPN to VPC => on-prem can resolve private zone" (VPN = network path only; on-prem
  DNS still walks public chain -> NXDOMAIN). Fixed after one narrow question.

- Resolver endpoints: inbound (on-prem -> VPC, on-prem DNS forwards to endpoint IPs), outbound
  (VPC -> on-prem, needs forwarding rule). User got inbound right.
  Misconceptions: thought endpoint type "depends on the service" and that EC2->RDS app traffic
  makes RDS "inbound"/EC2 "outbound"; then said EC2->RDS same VPC needs 1 endpoint (confused the
  built-in VPC+2 resolver with endpoints). Fixed: endpoints only for DNS queries crossing
  VPC<->on-prem; same-VPC needs 0. Re-test unprompted.

next (resume here):
1. Open with the pending review check (taught as two phases: Phase 1 registration steps 1-3 =
   buy at GoDaddy / create hosted zone + record / set NS at GoDaddy; Phase 2 lookup steps #1-#6
   = browser->resolver, root, TLD, Route 53, resolver returns+caches, browser hits server):
   (a) DONE (session 2, with hints)
   (b) DONE: self-corrected to #4, and unprompted linked TTL cache (stays wrong for TTL even after fix)
   (c) DONE after 1 hint. RECURRING: first said TLD data is stored by GoDaddy (registrar) -> still
       mixes registrar into lookup. Re-test unprompted later (3rd time this weak spot appeared).
2. (session 2) formula transfer DONE unprompted (10x2+300=320, TTL dominates). Next:
   HC types DONE. Alias transfer DONE unprompted (CloudFront apex=Alias, external blog=CNAME).
   Routing policies skipped at user's request (one check passed). Next: skill 6. Old note: primary 1.1.1.1 / standby 2.2.2.2, TTL 60,
   primary dies 10:00 -> how long until users move? (detect: interval x failure threshold,
   e.g. 30s x 3 = ~90s, + up to TTL 60s of cache).
3. Re-test skill 2 unprompted later (e.g. "registered domains" vs hosted-zone NS gotcha).
```
