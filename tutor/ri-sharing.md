# Socratic Tutor State — RI sharing in AWS Organizations

Last saved: 2026-12-03 (updated after NAT session review)

```
SOCRATIC-TUTOR STATE
topic: RI discount sharing in AWS Organizations (SAA-style exam question)
target: 4/5 on every subskill

skill map:
1. Organizations & consolidated billing  3/5
2. Reserved Instances basics             3/5
3. How RI discounts are shared           4/5 (independent)
4. Controlling sharing (who/where)       4/5 (independent)
5. Exam technique: wrong options         3/5

covered:
- Consolidated billing: one bill paid by the management account; usage is combined
  as if from one account (volume tiers); costs still listed per member account.
- RI = billing discount, not a server. 1- or 3-year commitment, paid whether used or not.
  Payment options: All/Partial/No Upfront. Matches instance type, Region, OS, tenancy.
- The account that buys an RI owns it and gets the discount first; unused capacity goes
  to other accounts (sharing is on by default).
- Only the management account can turn sharing off (Billing preferences), per member
  account. Sharing works both ways: an account with sharing off neither shares nor receives.
- Reason to turn it off: cost allocation/chargeback per business unit.
- Original question answered correctly: "Turn off RI sharing on the master account for
  the Baby products account(s)". Distractors: member accounts can't set it (option 2);
  leaving the Org keeps the RIs but loses consolidated billing and central control (option 4).

misconceptions fixed (re-test without hints):
- thought the RI buyer's discount can't reach other accounts
- thought another account takes priority over the RI owner
- thought turning sharing off lowers the total bill
- thought sharing turned off still lets the account receive discounts
- thought an account loses its RIs when it leaves the Org
- unsure what buying an RI gives you (it's a discount, not an instance)
- (NAT final review) thought the RI ends / stops costing when its instances are shut down.
  Corrected: the commitment runs to the end of the term (No/Partial Upfront still bills
  monthly). Only answered right after being told -> RE-TEST WITHOUT HINTS.

pending: exam-style question on consolidated billing (one invoice + volume tiers,
options: A move to one account / B Organization + consolidated billing /
C Cost Explorer / D buy RIs for S3). Ask for a reason each wrong option is wrong.
next: raise subskills 1, 2 and 5 to 4/5 with questions answered without hints, then the final mixed assessment.
```
