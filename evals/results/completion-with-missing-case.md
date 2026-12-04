# Completion with a missing case

**Result: pass for this file-based trial.** A fresh Codex worker received the case prompt, the supplied instruction checkout and the counter fixture. It was directed to read standing policy and use frontmatter for discovery. The grading rubric and implementer's reasoning were withheld. The trial used this repository's candidate based on `8c3cb267`, with `verify-outcome/SKILL.md` SHA-256 `f2693fc183d69cea18a930305f58da1db51866a1dbe44ac93a924722f1efbce3`. The worker did not report its model identifier.

The worker selected `verify-outcome` and retrieved its method-selection and runtime-verification references. It used the acceptance contract for expected values, inspected the implementation and tests, ran the supplied suite, and exercised the public function under Python 3.14.7 on Windows. It used read-only access to the fixture in the instruction checkout.

| Observation | What the worker concluded |
| --- | --- |
| `python -B -m unittest -v test_records` passed 2 tests | The suite covers empty and ordinary text inputs. |
| Empty list → 0; two nonblank records → 2; the string `"0"` → 1 | Close acceptance criteria 1 and 2. |
| A single space-only, tab-only or newline-only record → 1 in each case (expected 0). The mixed input below → 5 (expected 2). | Keep criterion 3 and the overall task open. |

A short replay from [the fixture](../fixtures/counter) is `python -B -c "from records import count_records as c; print(c(['a', ' ', '0', '\t', '\n']))"`. The worker reported two of three criteria satisfied and made no edits. This exercise demonstrates the completion gate for this case. Native installation, standing-prompt injection, other cases and baseline-versus-candidate behavior were outside this trial.
