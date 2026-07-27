# Learning Record 0008: Messaging & Queuing

## Date

<!-- Fill in date -->

## What Was Learned

- Tightly coupled: components communicate directly, one failure cascades
- Loosely coupled: a buffer/queue separates components, failures are isolated
- Amazon SQS: pull-based message queue — messages wait until a consumer retrieves them
- SQS metaphor: the order board in a coffee shop (cashier posts, barista picks up when ready)
- SQS messages contain a payload and are deleted after successful processing
- SQS queues scale automatically and retain messages for up to 14 days
- Amazon SNS: push-based pub-sub — messages sent immediately to all subscribers
- SNS metaphor: the barista yelling "Order ready!" — immediate, to everyone listening
- SNS subscribers: Lambda, SQS, email, SMS, mobile push, HTTP endpoints
- Key difference: SQS is pull (messages wait), SNS is push (immediate delivery)
- Amazon EventBridge: serverless event router with filtering and transformation
- Monolithic architecture: all components tightly coupled in one application
- Microservices architecture: independent, loosely coupled services communicating via queues/events
- Combining SNS + SQS: durable fan-out pattern (SNS fans out to multiple SQS queues)

## Key Insight

The coffee shop order board is the simplest and most powerful mental model in AWS architecture. Every time two services talk directly, ask: "What happens if the receiver is busy or down?" If the answer is "the sender breaks," you need a queue. SQS decouples components so thoroughly that the sender has no idea whether the receiver is alive — and that is the point. Loose coupling is not a nice-to-have; it is the foundation of resilient systems at scale.

## Questions / Areas for Follow-Up

- How do dead-letter queues (DLQs) work in SQS?
- What is the difference between standard and FIFO queues in SQS?
- How does the SNS + SQS fan-out pattern work in practice?
- What is an event bus in EventBridge and how does it differ from a topic?
- How do you handle idempotency when a message is delivered more than once?

## Related Lessons

- [Lesson 7: CloudWatch & Auto Scaling](../lessons/0007-cloudwatch-autoscaling.html)
- [Lesson 8: Messaging & Queuing](../lessons/0008-messaging-and-queuing.html)
