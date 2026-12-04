---
name: production-reliability
description: Design and verify production changes, deployment strategies, observability and resilience.
---
# production-reliability

Read [deployment and resilience](references/deployment.md). Identify blast radius, reversibility, dependencies, environment differences, security and side effects. Choose rollout strategy, monitoring, rollback and acceptance thresholds before rollout. Verify deployment configuration, production-specific behavior, actual performance and recovery. Use representative traffic safely; isolate side effects. Obtain authorization for production traffic, fault injection and deployment. Monitor during and after rollout; passing pre-production tests is insufficient. Record measured outcomes and unverified scope; convert production failures into reproducible regression tests and automated safeguards.
