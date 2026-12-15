```
SOCRATIC-TUTOR STATE
topic: VPC DNS attributes (enableDnsSupport / enableDnsHostnames) + Route 53 private hosted zone (exam 100069 Q28)
language: Vietnamese
target: 4/5
status: options walked + transfer done; Anki cards next

skill map:
1. Amazon-provided DNS resolver (VPC CIDR+2 / 169.254.169.253)       2/5
2. enableDnsSupport: what turns off when false                       3/5
3. enableDnsHostnames: what it controls                              2/5
4. Private hosted zone: VPC association + both attributes true       4/5
5. PHZ across peered VPCs (each VPC must be associated)              4/5
6. Record choice: A vs CNAME, private IP vs Elastic IP               3/5

covered:
- User answered Q28 correctly (A) by guessing between A and D.
- Before tutoring was requested, I explained: CNAME can't point to an IP; D wrong (DnsSupport=false, EIP is public). Diagnostic may be skewed for 2 and 6.

weak spots / misconceptions:
- Thought CNAME could map to an IP address.
- Thought EC2 sends DNS queries to an external resolver via the IGW (it's the VPC+2 Amazon resolver, works without IGW).
- DnsHostnames=false: said no public hostname (right) but explanation muddled.
- Peered VPC must be associated with the PHZ: right.
- Resolver: missed 3x that DNS resolution works without IGW/NAT (resolution vs connectivity); explained directly. Then got "could not resolve host" = DNS leg, not NAT (right).
- PHZ: X (support on, hostnames off) -> public ok, PHZ fails; fix hostnames=true (got it via multiple choice).
- Records: EC2 -> A, RDS endpoint -> CNAME (IP changes on failover); private IP not EIP (EIP goes via internet, exposure): all right.
- Q28 walk: PHZ, A record, both true; B/C public, C CNAME->IP + both false (needed hint), D DnsSupport false + EIP via internet. Asked good q: resolution happens in the CLIENT's VPC (so client VPCs need association + attributes).
- Transfer: Redis in Shared VPC, PHZ only on Shared -> App1 can't resolve -> associate App1 (right; didn't mention App2).
- Named enableDnsHostnames for resolver switch; can't recall exact name (ok, recognition only). Then X/Y attribute contrast right.

next (resume here):
1. Teach 1 (resolver VPC+2, no IGW needed, answers PHZ + public), then 2, 3, 6, walk Q28, recap, transfer.
```
