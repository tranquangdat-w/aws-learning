# Socratic Tutor State — MERN app credentials + hybrid deployment

Last saved: 2026-12-09

```
SOCRATIC-TUTOR STATE
topic: MERN app on RDS MariaDB, running on on-prem servers + Reserved EC2; DB credentials
       encrypted at rest + in transit; automate deployment in the MOST secure way (SAA/SAP question)
       Options: A = Parameter Store SecureString + Elastic Beanstalk;
       B = PS SecureString + "attach this IAM POLICY to the instance profile" + "associate the same
           POLICY to the on-prem instances" + CodeDeploy;
       C = Secrets Manager w/ rotation + role reading from Parameter Store + Elastic Beanstalk;
       D = PS SecureString + role -> EC2 + IAM SERVICE ROLE for on-prem servers + CodeDeploy.
       Correct = D (user first pasted only A-C; D arrived later).
       TUTOR ERROR (2026-12-09): tutor wrongly treated B as correct and told the user B's
       "associate the same policy to on-prem" wording was fine. It is not: a policy can't be attached
       to a server or used as an instance profile; it attaches to an identity (role). User's first
       recap ("B wrong: must use an IAM service role for on-prem") was essentially right.
language: Vietnamese
target: 4/5 on every subskill
status: question DONE + transfer passed (rotation variant -> Secrets Manager, GetSecretValue + kms:Decrypt)

skill map:
1. Parameter Store / SecureString (KMS at rest, TLS in transit)   3/5
2. Secrets Manager vs Parameter Store (rotation, cost)            4/5
3. Elastic Beanstalk scope (AWS-only, no on-prem)                 4/5
4. CodeDeploy (EC2 + on-prem targets, agent)                      3/5
5. IAM credentials for on-prem servers                            3/5
6. Ruling out options (incl. internal inconsistency in C)         4/5

covered:
- Parameter Store = SSM key/value store for config AND secrets; types String/StringList/SecureString;
  only SecureString is encrypted (KMS key aws/ssm or CMK). Reading plaintext needs
  ssm:GetParameter + kms:Decrypt (user correctly predicted AccessDenied without kms:Decrypt).
- Secrets Manager vs Parameter Store: both KMS + TLS + IAM; SM has native rotation (RDS incl.
  MariaDB), random password generation, cross-region replication, ~$0.40/secret/month;
  PS standard tier free, no native rotation. User: DIY rotation = Lambda + EventBridge schedule,
  and must change password on BOTH the DB and the store (got this after one narrowing question).

- Beanstalk = PaaS, owns infra via CloudFormation (EC2, ASG, ELB, SG, alarms, S3); AWS-only.
  User defended vs devil's advocate (CFN/ALB only declare AWS resources); missed scale/replace angle.
- CodeDeploy vs CodePipeline clarified; user: CodeDeploy only deploys + runs scripts on existing
  servers, so works on-prem; Beanstalk builds infra.
- On-prem IAM: no instance profile; long-term IAM user keys vs temp creds (SSM hybrid activation,
  CodeDeploy IAM session ARN, IAM Roles Anywhere). User: temp creds expire, keys live until deleted.
- Spaced review subskill 1: recalled ssm:GetParameter + kms:Decrypt unprompted; in-transit needed
  2 hints before answering "SSL" (TLS/HTTPS).

- At rest vs in transit explained (KMS vs TLS); DB connection to RDS = in transit, TLS,
  require_secure_transport. User answered correctly.
- Options: A fails (Beanstalk can't do on-prem; recalled reason unprompted -> subskill 3 = 4).
  C: found both flaws (SM stored but role reads PS; Beanstalk). B: explained at rest/in transit/
  CodeDeploy; on-prem identity needed 2 narrowing questions (IAM role via hybrid activation, temp creds).
- Devil's advocate: hypothetical D (Secrets Manager wired correctly + CodeDeploy) -> user picks D
  for automatic rotation (correct).

- Review subskill 5 FAILED twice (could not name Activation Code + ID) -> lowered to 2, explained
  directly; then answered "expired activation doesn't affect registered node (uses machine identity
  for temp creds)" correctly -> back to 3. Needs hands-on (labs/ssm-hybrid-activation.md).
- User asked how an mi- ID alone proves identity. Explained + verified (docs + amazon-ssm-agent
  source): agent generates RSA key pair; RegisterManagedInstance sends ActivationCode + ActivationId
  + PublicKey + Fingerprint; later requests (RequestManagedInstanceRoleToken) are RSA-signed with the
  private key; temp creds in /root/.aws/credentials; KeyAutoRotateDays rotates the private key;
  deregister -> agent can't refresh its token; expired activation doesn't affect registered nodes.
  Not documented: where the private key is stored, whether issued creds are revoked on deregister.

weak spots / misconceptions:
- hybrid activation: forgot Activation Code + Activation ID (registration proof)
- (retracted) tutor had flagged the user's B-elimination as a misreading; it was actually correct.
- Distinguish policy vs role vs instance profile precisely (instance profile contains a ROLE; a
  role contains POLICIES; on-prem gets a role via hybrid activation service role).
- in-transit protection: did not name TLS/HTTPS without hints
- thinks CodeDeploy "runs the deployment pipeline" (confusing with CodePipeline)
- said Elastic Beanstalk deploys to EC2 but did not state it cannot manage on-prem servers
- on-prem IAM: answered "uses SSM command to call EC2 on AWS" (does not know hybrid activation /
  IAM credentials for on-prem / CodeDeploy on-prem registration)

- User found both "policy" misuses in B (on-prem + "policy to instance profile"; instance profile
  holds exactly one role). User dislikes repeating explanations already given: accept answers
  spread across turns instead of demanding a re-written recap.
- User wants to verify tutor claims against docs; cite sources for mechanism-level claims.

next (resume here):
1. Pending question: attacker knows only the mi- ID -> can they get creds? (no: needs the private
   key signature). If they copy the private key -> deregister-managed-instance; why a window remains
   (already-issued temp creds valid until expiry).
2. Subskill 4 unprompted: what must be installed on an on-prem server for CodeDeploy (agent +
   registration), and CodeDeploy vs CodePipeline.
3. Subskill 5 unprompted: name Activation Code + ID. Subskill 1: name TLS for in-transit unprompted.
Labs: labs/ssm-hybrid-activation.md (personal account + VM); Lab Maker has no Systems Manager.
```
