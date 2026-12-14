# Socratic Tutor State — SCP at root blocks AWS Config for a newly joined account (Onboarding OU)

Last saved: 2026-12-14

```
SOCRATIC-TUTOR STATE
topic: SCP deny list at org root blocks AWS Config changes in an acquired account; pick the
       low-overhead fix (temporary Onboarding OU, move SCPs from root to Production OU)
language: Vietnamese
target: 4/5 on every subskill
status: TARGET REACHED 2026-12-14 (all 4/5)

question options:
A. Switch root SCPs from deny list to allow list; temporarily allow Config for new account
B. Temporary Onboarding OU with SCP allowing Config (root SCPs unchanged), then move to Production
C. Remove the Config restriction from root SCPs + Service Catalog with Config policies org-wide
D. Move SCPs from root to Production OU; temporary Onboarding OU allowing Config; then move  <- correct

skill map:
1. SCP never grants, only limits (explicit Deny wins)          4/5 (independent)
2. SCP inheritance Root -> OU -> account (Deny at top is final) 4/5 (independent)
3. Deny list vs allow list (FullAWSAccess, implicit deny)       4/5 (independent)
4. OU as policy boundary / moving accounts between OUs          4/5 (independent)
5. Long-term management overhead judgement                       4/5 (independent)
6. Exam technique: ruling out wrong options                      4/5 (independent)

covered:
- Diagnostic Q1: root SCP Deny config:* + AdministratorAccess -> said Deny, reason vague
  ("SCP khong cho phep"), did not say "explicit deny".
- Diagnostic Q2: root Deny config:* + OU SCP Allow config:* -> said ALLOW (wrong).
- Diagnostic Q3: removing FullAWSAccess from an OU -> accounts can do nothing (correct).
- Diagnostic Q4: rejected B because "an extra temp OU = overhead" (wrong reason).

weak spots / misconceptions:
- (resolved once, RE-TEST) Believed an OU Allow overrides a root explicit Deny.
- (resolved once) Treated a temporary OU itself as long-term overhead.
- (resolved) Deny/allow list terms — recalled unprompted 2026-12-14.
- (partial) Recap of A mentioned only overhead, not the org-wide security hole.
- (from organizations-scp.md) FullAWSAccess role in deny-list strategy — now answered right once.

- Taught: evaluation = every level must Allow + any explicit Deny on path wins. User then
  said B fails on mechanism (root Deny), not overhead.
- D: new account Allow, Production accounts unchanged; extra "Allow config:*" redundant with
  FullAWSAccess (user got this).
- Had to be told what deny list / allow list are; then got allow-list overhead (DynamoDB).
- C: Service Catalog distributes approved CFN templates, does not block APIs; after C a
  Production admin can DeleteConfigRule.
- Recap: picked D; A overhead, B root Deny, C opens forbidden perm org-wide; D one-time
  change, Onboarding OU reusable for future acquisitions.

next:
- Transfer PASSED: region-restriction SCP at root blocks Sandbox OU allow; fix = move SCP-R
  to Production OU. Spaced review: A's security flaw (Config opened to ALL
  accounts) — omitted in recap; deny list vs allow list definitions.
```
