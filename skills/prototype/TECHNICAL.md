# Technical Prototype

A short script or test that checks whether an approach will actually work: a service is reachable from where the workers run, a library handles the real input, two modules fit together, a step stays under a time or usage limit. Use it when reading the source or docs cannot settle the question. It produces evidence for one [premise](../../GLOSSARY.md), not a feature.

## Process

1. **State the question and the check before writing code.** Name the premise, the decisions and work that rely on it, the alternatives (including reusing what exists, or changing nothing), the pass/fail check, and a time limit. Write these at the top of the prototype.
2. **Use the real thing when the real thing is the question.** If the question is access, integration or performance, run against the real dependency, version and environment, using a sandbox or read-only access. A fake or fixture only shows how your code behaves against the fake; label that evidence "fixture only". Never touch production data.
3. **Make it reproducible.** One command runs it. Record the command, the revision and the inputs. Include the failure case that would fool you (for example a cached or mocked response). For a comparison, measure each option the same way, including setup and retries, and repeat it if the result is close.
4. **Report the verdict.** Supported, contradicted or unresolved, with the observed output, what it does not show, and the next cheapest check if it is unresolved. Stop at the time limit; a check that did not finish is unresolved, not passed. Take the verdict back to the grill or spec.
