# Test selection
| Method | Use and evidence | Limits |
|---|---|---|
| Unit | isolated logic; deterministic assertions | misses integration |
| Component | module/UI public behavior; realistic fixture | misses cross-system flow |
| Integration | actual interactions and external dependencies; test environment | misses some production effects |
| E2E | complete user flow; recorded result | slower; narrower paths |
| Acceptance | original user requirements; independent oracle | incomplete if requirements incomplete |
| Regression | reproduce original bug red, then green; automated safeguard | covers specific failure |
| Property-based | generate inputs, assert properties/invariants, save seeds | depends on generator and property |
| Fuzz | malformed, unusual or adversarial inputs and interactions; preserve crash seed | absence of failures is not proof |
| Mutation | inject faults; measure tests that kill mutants | equivalent mutants and cost |
| Coverage | identify untested code/branches | high coverage is not correctness or test quality |
| Contract | verify agreed interface and behavioral expectations independently | cannot prove all consumer behavior |
| Performance benchmark | reproducible workload, baseline, threshold and regression | environment-sensitive |
| Load | expected/high demand; latency, throughput, error rate | may miss prolonged degradation |
| Soak | prolonged execution; memory leaks, resource exhaustion, degradation | costly and time-bound |
| Threat modeling | when trust boundaries or sensitive data flows change, review assets, threats and mitigations | a model identifies concerns; it does not demonstrate runtime behavior |
| Static application security testing (SAST) | scan changed code for supported unsafe patterns; triage findings against context | false positives, language support and runtime configuration limit conclusions |
| Authorized penetration testing | when the owner requires an independent security assessment, use the agreed scope, qualified assessor's report and remediation evidence | results cover the approved assets, conditions and time window |
| Usability | realistic user interactions and observed UI behavior | limited scenarios/population |
| Boundary values | exercise the limit and immediate neighbors when a range or transition matters | sampling a boundary does not cover the whole domain |
| Invalid input | submit representative malformed or out-of-domain values through the public interface; observe rejection and retained state | only the exercised invalid classes are covered |
| Failure conditions | simulate an unavailable dependency or interrupted operation in an isolated test; check error handling and persisted state | a simulated failure can omit real dependency behavior |
| Recovery | after a controlled interruption, restore the dependency or restart and check correctness of retries, state and side effects | only the exercised recovery paths and timing are demonstrated |
Use fixtures and type-safe test data builders; mock external APIs, time and randomness rather than internal modules unnecessarily. Fast feedback loops; targeted tests and type checks during changes, relevant complete suite before integration.
