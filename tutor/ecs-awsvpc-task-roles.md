```
SOCRATIC-TUTOR STATE
topic: ECS awsvpc network mode, task-level security groups, IAM roles for tasks (exam 100069 Q23)
language: Vietnamese
target: 4/5
status: diagnostic done; teaching subskill 1

skill map:
1. ECS network modes (awsvpc / bridge / host): who gets ENI + IP     1/5
2. Security groups at task level vs EC2 level                        2/5
3. Container-level network monitoring (Flow Logs on task ENI)       2/5
4. Credentials: task role vs instance role vs env-var credentials    2/5
5. Task role vs task execution role                                  0/5
6. Ruling out Q23 options B, C (A skipped by user)                   2/5

covered:
- Flagged App Runner closed to new customers (replacement: ECS Express Mode).
- User answered Q23 correctly (D) on the exam.

weak spots / misconceptions:
- Didn't know bridge mode (guessed containers share host network: right).
- Reasoned well: shared ENI -> can't SG per container; Flow Logs can't tell which container.
- Env-var creds: saw leak risk. Chose instance role but didn't notice all containers on host share it.
- Task role vs execution role: wrong (thought taskRole = who can call the task, execution = what task can do).

next (resume here):
1. Teach 1 (awsvpc = ENI per task), then 2, 3, 4 (instance role shared by all containers), 5, walk B/C, recap, transfer.
- User: skip option A (App Runner) entirely.
```
