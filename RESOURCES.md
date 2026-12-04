# Amazon DynamoDB Resources

## Knowledge

### Partition Key & Sort Key
- [AWS Docs: Best practices for using sort keys to organize data](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-sort-keys.html)
  Composite sort keys (`country#region#city`), range queries with `begins_with`/`between`. Use for: modelling hierarchical / one-to-many data.
- [AWS Database Blog: Choosing the Right DynamoDB Partition Key](https://aws.amazon.com/blogs/database/choosing-the-right-dynamodb-partition-key/)
  High-cardinality keys, composite keys, write sharding with random suffixes, hot partitions. Use for: picking a partition key, diagnosing hot partitions.

### LSI vs GSI
- [AWS Docs: Improving data access with secondary indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SecondaryIndexes.html)
  The canonical LSI vs GSI comparison table. Use for: any "which index?" decision.
- [AWS Docs: General guidelines for secondary indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes-general.html)
  Quotas (20 GSI default / 5 LSI), 10 GB item-collection limit for LSI, shared vs separate throughput, projections. Use for: index limits and projection design.
- [AWS re:Post: Differences between GSI and LSI](https://repost.aws/knowledge-center/dynamodb-gsi-lsi-difference)
  Short Q&A summary. Use for: quick review.

### RCU / WCU calculation
- [AWS Docs: DynamoDB provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html)
  Definitions: 1 RCU = 1 strongly consistent read/s (≤4 KB) or 2 eventually consistent; 1 WCU = 1 write/s (≤1 KB). Use for: all capacity arithmetic.
- [AWS Database Blog: Calculate reserved capacity recommendations](https://aws.amazon.com/blogs/database/calculate-amazon-dynamodb-reserved-capacity-recommendations-to-optimize-costs/)
  Worked examples (100 KB/s write → 100 WCU; 400 KB/s strong read → 100 RCU). Use for: practising the maths, on-demand vs provisioned.

### Throttling & Exponential Backoff
- [AWS Docs: Error handling with DynamoDB (retries & backoff)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.Errors.html)
  Which errors to retry (5xx, `ProvisionedThroughputExceededException`, `ThrottlingException`), SDK built-in backoff. Use for: retry logic.
- [AWS re:Post: Why is my DynamoDB provisioned table throttled?](https://repost.aws/knowledge-center/dynamodb-table-throttled)
  Per-second vs per-minute metrics, burst capacity, hot partitions. Use for: troubleshooting throttling in production.
- [AWS Architecture Blog: Exponential Backoff and Jitter (Marc Brooker)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)
  Why jitter matters, with simulations. Use for: understanding the algorithm deeply.

### DynamoDB Streams
- [AWS Docs: Change data capture for DynamoDB Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html)
  24h retention, exactly-once, per-item ordering, view types (KEYS_ONLY / NEW_IMAGE / OLD_IMAGE / NEW_AND_OLD_IMAGES). Use for: Streams + Lambda triggers.
- [AWS Docs: Change data capture — Streams vs Kinesis Data Streams](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/streamsmain.html)
  Comparison table (retention, consumers, duplicates). Use for: choosing a CDC option.

### TTL
- [AWS Docs: Using time to live (TTL)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/TTL.html)
  Epoch-seconds Number attribute, deletes within a few days, no WCU consumed, appears in Streams as service delete. Use for: everything TTL.
- [AWS Docs: Computing TTL](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/time-to-live-ttl-before-you-start.html)
  `createdAt + 90 days` pattern. Use for: implementing TTL in code.

### DAX
- [AWS Docs: In-memory acceleration with DAX](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html)
  What DAX is, write-through, eventually consistent reads only. Use for: overview.
- [AWS Docs: Configuring your DAX cluster — item cache vs query cache](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-config-considerations.html)
  Item cache (GetItem/BatchGetItem) vs query cache (Query/Scan), invalidation behaviour. Use for: DAX consistency gotchas.

### Optimistic Locking (Conditional Writes)
- [AWS Docs: Optimistic locking with version number](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/BestPractices_OptimisticLocking.html)
  Version attribute + condition expression → `ConditionalCheckFailedException`. Use for: the core pattern.
- [AWS Database Blog: Handle conditional write errors in high concurrency scenarios](https://aws.amazon.com/blogs/database/handle-conditional-write-errors-in-high-concurrency-scenarios-with-amazon-dynamodb/)
  `ReturnValuesOnConditionCheckFailure`, counters. Use for: real-world concurrency handling.

### Cross-cutting (data modelling depth)
- [Book: _The DynamoDB Book_ by Alex DeBrie](https://www.dynamodbbook.com/)
  The most-recommended deep text on single-table design and access patterns. Use for: going beyond the docs.
- [DynamoDBGuide.com by Alex DeBrie (free)](https://www.dynamodbguide.com/)
  Free walk-through of keys, indexes, expressions. Use for: free alternative to the book.

## Wisdom (Communities)

- [AWS re:Post](https://repost.aws/) (filter by the Amazon DynamoDB tag)
  Official AWS Q&A, answered by AWS staff. Use for: design reviews, throttling issues.
- [r/aws](https://www.reddit.com/r/aws/)
  Large practitioner subreddit. Use for: "how do you do X in prod" questions.

## Gaps
- Mission not yet defined (exam vs. real project) — resource priority may change once known.
