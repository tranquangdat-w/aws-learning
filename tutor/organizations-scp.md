# Socratic Tutor State — AWS Organizations & SCP (allow/deny services per account)

Last saved: 2026-12-07

```
SOCRATIC-TUTOR STATE
topic: Centrally allow/deny AWS services per account / OU (SAA-style exam question)
language: Vietnamese
target: 4/5 on every subskill

skill map:
1. Organizations & OU                      4/5 (independent)
2. SCP: what it is, where it attaches      4/5 (independent)
3. SCP vs IAM policy (root user)           4/5 (independent)
4. Identity Federation + IAM role          3/5
5. Cross-account access                    3/5
6. Exam technique: wrong options           4/5 (independent)

covered:
- IAM policies can't restrict an account's root user. SCP (Organizations level) can.
- SCP = guardrail / max permissions, never grants. Attaches to org root, OU, or a single
  account; inherited downward. Applies to root + all IAM users/roles of member accounts.
- Effective permission = intersection of SCP and IAM policy (user's words: "the intersection of SCP
  and IAM policy"). Transfer: OU SCP allow only ec2/s3 + AdministratorAccess -> no DynamoDB.
- Federation = log in with external IdP (AD, Google...), assume an IAM role -> who gets in
  + role permissions. Cross-account = principal in A assumes a role in B.
  Neither blocks root: root logs in directly, never passes through those roles.
- Original question solved unprompted: answer B (Organizations + SCP).
  A: federation, can't block root. C: IAM policy can't block root, not central.
  D: cross-account role assumption, can't block root, per-account config.

weak spots / misconceptions:
- (resolved-ish) Thought option C was wrong because it was "per account" — the question
  allows individual accounts; the flaw is IAM policy vs SCP. RE-TEST.
- (recurring) Described cross-account access as "connecting services between accounts".
  Corrected to role assumption; restated correctly once. RE-TEST without hints.
- (new, 2026-12-08) Deny-list review: answered EC2 blocked / DynamoDB allowed correctly, but
  justified DynamoDB only from the IAM side (AdministratorAccess); did not name FullAWSAccess
  as the SCP-side allow, nor what happens if it is removed (implicit deny). RE-TEST.
- First said federation "doesn't authorize" — it does (via role); real reason is root
  bypasses roles.

next:
- Spaced review: cross-account mechanism; why option C fails; SCP intersection with a
  Deny-list SCP variant (FullAWSAccess + explicit Deny). Exceptions: SCP does not affect
  the management account.
```
