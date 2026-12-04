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
| Security | threat modeling, SAST, authorized penetration tests | authorization and scope required |
| Usability | realistic user interactions and observed UI behavior | limited scenarios/population |
| Boundary/failure/recovery | invalid inputs, edges, dependency failures and recovery | selected cases only |
Use fixtures and type-safe test data builders; mock external APIs, time and randomness rather than internal modules unnecessarily. Fast feedback loops; targeted tests and type checks during changes, relevant complete suite before integration.
