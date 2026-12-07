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
4. Health checks                                                    0/5
5. Concepts (hosted zone, record types, alias, TTL, routing policy) 2/5 (TTL ok)
6. Other features (VPC Resolver, endpoints, DNS Firewall, Traffic Flow, Profiles)  0/5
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

next (resume here):
1. Open with the pending review check (taught as two phases: Phase 1 registration steps 1-3 =
   buy at GoDaddy / create hosted zone + record / set NS at GoDaddy; Phase 2 lookup steps #1-#6
   = browser->resolver, root, TLD, Route 53, resolver returns+caches, browser hits server):
   (a) skip step 3 -> which lookup step goes wrong? (#3: TLD points to GoDaddy)
   (b) wrong IP in the record -> which step? (#4 returns wrong IP; #6 hits wrong server)
   (c) GoDaddy down during a visit -> impact? (none: registrar is not in the lookup path)
2. Then skill 4 health checks. Pending question: primary 1.1.1.1 / standby 2.2.2.2, TTL 60,
   primary dies 10:00 -> how long until users move? (detect: interval x failure threshold,
   e.g. 30s x 3 = ~90s, + up to TTL 60s of cache).
3. Re-test skill 2 unprompted later (e.g. "registered domains" vs hosted-zone NS gotcha).
```
