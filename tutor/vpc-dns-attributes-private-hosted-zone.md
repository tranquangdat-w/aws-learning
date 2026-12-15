```
SOCRATIC-TUTOR STATE
topic: VPC DNS attributes (enableDnsSupport / enableDnsHostnames) + Route 53 private hosted zone (exam 100069 Q28)
language: Vietnamese
target: 4/5
status: diagnostic done; teaching subskill 1

skill map:
1. Amazon-provided DNS resolver (VPC CIDR+2 / 169.254.169.253)       1/5
2. enableDnsSupport: what turns off when false                       2/5
3. enableDnsHostnames: what it controls                              2/5
4. Private hosted zone: VPC association + both attributes true       3/5
5. PHZ across peered VPCs (each VPC must be associated)              3/5
6. Record choice: A vs CNAME, private IP vs Elastic IP               1/5

covered:
- User answered Q28 correctly (A) by guessing between A and D.
- Before tutoring was requested, I explained: CNAME can't point to an IP; D wrong (DnsSupport=false, EIP is public). Diagnostic may be skewed for 2 and 6.

weak spots / misconceptions:
- Thought CNAME could map to an IP address.
- Thought EC2 sends DNS queries to an external resolver via the IGW (it's the VPC+2 Amazon resolver, works without IGW).
- DnsHostnames=false: said no public hostname (right) but explanation muddled.
- Peered VPC must be associated with the PHZ: right.

next (resume here):
1. Teach 1 (resolver VPC+2, no IGW needed, answers PHZ + public), then 2, 3, 6, walk Q28, recap, transfer.
```
