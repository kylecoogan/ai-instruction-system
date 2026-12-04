# Deployment and resilience
- Shadow testing / traffic duplication: compare new and existing implementations on representative traffic; isolate writes, privacy-sensitive data and side effects. Measure divergences; no user disruption.
- Canary release: expose limited traffic; define health/error/latency thresholds, observation window, stop and rollback criteria before widening.
- Feature flag: separate deployment from feature activation; test disabled/enabled states; enable rapid deactivation and remove stale flags. This is not the same as canary traffic routing.
- Observability: structured logs, metrics, distributed traces, exception tracking; correlate failures and avoid logging secrets.
- Chaos engineering / fault injection: controlled authorized failure of infrastructure or dependencies; limit blast radius; test graceful degradation, resilience and recovery; abort when safety limits crossed.
- Real user monitoring (RUM): actual reliability, latency and experience that synthetic tests may miss; protect user privacy.
- Verify infrastructure and deployment configuration, expected production behavior and dependencies; monitor during and after deployment. Record baseline, changes, thresholds, evidence and residual risk.
