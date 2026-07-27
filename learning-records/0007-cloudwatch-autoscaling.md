# Learning Record 0007: CloudWatch & Auto Scaling Metrics

## Date

<!-- Fill in date -->

## What Was Learned

- CloudWatch collects infrastructure metrics (CPU, network, disk) automatically from EC2
- Custom application metrics (latency, request count, queue depth) can be published from code
- CloudWatch alarms watch metrics and trigger when thresholds are breached
- Alarm states: OK, ALARM, INSUFFICIENT_DATA
- Target tracking scaling maintains a metric at a specific value (simplest and most effective)
- Step scaling provides graduated responses based on alarm severity
- Simple scaling is legacy — use target tracking instead
- The feedback loop: metrics → alarm → scaling action → capacity adjustment → metric stabilization
- CloudWatch is the "manager watching the dashboard" that makes Auto Scaling intelligent

## Key Insight

Auto Scaling without CloudWatch is blind. The metrics determine not just *when* to scale, but *how much* and *in which direction*. Choosing the right metric is critical — CPU utilization is common but often misleading; request latency or queue depth usually reflect actual user experience better. Target tracking policies automatically adapt to changing traffic patterns, eliminating the need to manually tune thresholds.

## Questions / Areas for Follow-Up

- How do you publish custom metrics from an application to CloudWatch?
- What is predictive scaling and how does it differ from reactive scaling?
- How do you set up scaling policies for scheduled events (e.g., Black Friday)?
- What is the cooldown period and how should it be configured?
- How does CloudWatch integrate with other AWS services beyond EC2?

## Related Lessons

- [Lesson 5: Scaling Out vs Scaling Up](../lessons/0005-scaling-out-vs-up.html)
- [Lesson 6: Elastic Load Balancing](../lessons/0006-elastic-load-balancing.html)
- [Lesson 7: CloudWatch & Auto Scaling Metrics](../lessons/0007-cloudwatch-autoscaling.html)
