# Socratic Tutor State — CloudHSM for SSL private key + secure, durable logs

Last saved: 2026-12-08

```
SOCRATIC-TUTOR STATE
topic: Bank web app — SSL private key must never leave corporate control (CloudHSM),
       TCP load balancing, HA across AZs, encrypted durable logs (SAA-style exam question)
language: Vietnamese
target: 4/5 on every subskill
status: question NOT done — user has not yet given an unprompted full recap of A-D

question options:
A. ELB TCP + web servers fetch SSL private key from private S3 on boot + logs to S3 SSE
B. ELB TCP + CloudHSM performs SSL transactions + logs to S3 SSE
C. ELB TCP + CloudHSM in two AZs performs SSL transactions + logs to S3 SSE   <- correct
D. ELB with SSL offload (key uploaded to LB) + logs to instance store encrypted with random AES key
(user has already reached C; the walk-through of all options is done)

skill map:
1. SSL/TLS termination (HTTPS offload vs TCP passthrough, where the key lives)  3/5
2. CloudHSM (dedicated HSM, keys non-exportable, vs KMS)                          2/5 (regressed)
3. High availability (multi-AZ; CloudHSM cluster across AZs)                      4/5 (independent)
4. Durable log storage (S3 vs instance store)                                     4/5 (independent)
5. Log encryption + who can decrypt (S3 SSE, KMS, access control)                3/5
6. Exam technique: ruling out wrong options                                       3/5

covered:
- Diagnostic: knows KMS + envelope encryption; instance store is ephemeral, S3 is durable;
  a single-AZ component dies with its AZ, so deploy across AZs.
- SSL termination: HTTPS offload = key on the LB; TCP passthrough = key used at the backend.
  Listener table: ALB HTTP/HTTPS; NLB TCP/TLS/UDP (NLB TLS also terminates, so it needs the key).
  Under a "company exclusively controls the key" rule -> NLB TCP + CloudHSM.
- CloudHSM: HSM = Hardware Security Module; dedicated single-tenant, lives in AWS DC, ENI in
  your VPC; keys created inside the HSM, non-extractable; web server sends "sign X", gets back a
  signature ("safe that does math" analogy). Client-HSM channel is encrypted end to end.
- HA: a single HSM = SPOF (handshake fails -> site down). Cluster with 2+ HSMs across AZs,
  keys auto-synced within the cluster; cross-region needs a backup copy + a new cluster.
  Multi-AZ = HA, multi-region = DR (user agreed multi-region is overkill here).
- Logs: SSE-S3 (S3-managed key, GetObject is enough) vs SSE-KMS (also needs kms:Decrypt,
  CloudTrail audit) vs SSE-C. Instance store + random AES key fails (ephemeral, no access control).
- Exam trick: A/B/C share "S3 SSE" for logs -> compare only the parts that differ.
- Options: A fails (key file in S3, copied onto the server); D fails (key exported as a file and
  uploaded to the ELB + logs on instance store); B fails (single HSM, not HA); C correct.
- "SSE-KMS-encrypted key file in S3" still fails: the key is decrypted onto the web server.
- Transfer: no key constraint + least ops + auto-renew -> ALB HTTPS + ACM (correct; missed the
  CPU offload benefit).

weak spots / misconceptions:
- (RE-TEST, regression) Said "HSM downloads the private key to the web server" / "they exchange
  the private key". Explained directly after 3 misses: only sign requests and signatures cross;
  the key never leaves the HSM. Ask unprompted next time.
- (RE-TEST) Conflated the two secrets: SSL private key (CloudHSM) vs log encryption key
  (SSE/KMS). Said SSE-KMS controls who accesses the SSL key, and that D's AES key relates to it.
- (fixed once, re-test) Thought a failed HSM means data is "sent as plaintext"; actually the
  handshake fails and the browser shows an error.
- Did not recall listener types (ALB/NLB) when asked.
- Recap was thin: justified C only by "HA", and D only by the logs.

next (resume here):
1. Spaced review, no hints: "In a TLS handshake with CloudHSM, what travels between the web
   server and the HSM?" Then: "Which secret does CloudHSM protect and which one does SSE-KMS
   protect in this question?"
2. Full unprompted recap of the bank question: requirements, why C, why A/B/D each fail
   (A key file, B single AZ, D key uploaded to ELB + instance store logs).
3. Then re-check listener types (NLB TCP vs TLS) and raise levels per the 2-check rule.
```
