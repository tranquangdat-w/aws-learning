```
SOCRATIC-TUTOR STATE
topic: Federated access for a mobile app with LDAP + custom IdP: SAML 2.0 / OIDC + Cognito identity pools vs IAM Identity Center (exam 100069 Q34)
language: Vietnamese
target: 4/5
status: diagnostic in progress (Q1)

skill map:
1. Authentication vs authorization                                   ?/5
2. Federation: external IdP -> STS temporary creds -> IAM role       ?/5
3. SAML 2.0 federation via IAM identity provider (LDAP behind IdP)   ?/5
4. OIDC + Cognito identity pools for mobile apps                     ?/5
5. IAM Identity Center scope (workforce browser SSO)                 ?/5
6. Ruling out B (custom tokens in DynamoDB, no IAM roles), A, E      ?/5

covered:
- User answered Q34 BD (wrong; correct CD). Answer is visible in the md already.

weak spots / misconceptions:

next (resume here):
1. Diagnostic: AuthN vs AuthZ; how federated user gets AWS creds; SAML vs OIDC; Identity Center.
```
