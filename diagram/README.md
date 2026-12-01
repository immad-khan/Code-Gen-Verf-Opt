# TIVR verification diagrams

These editable diagrams describe the repository's current code-generation and verification flow. Open any `.drawio` file in [diagrams.net](https://app.diagrams.net/) with **File → Open From → Device**, or import it into draw.io / diagrams.net.

## Files

- `verification_workflow.drawio` — end-to-end activity flow from task selection and LLM generation through strict verification, pass/fail/unverified handling, and bounded repair.
- `verification_sequence.drawio` — sequence diagram (SD) of benchmark, prompt, extraction, verifier, pytest, differential workers, taxonomy mapping, and repair feedback.
- `verification_architecture.drawio` — component architecture showing generation/repair, the `ProjectVerifier`, test/static gates, isolated workers, taxonomy/reporting, and benchmark outputs.
- `verification_pipeline.drawio` — detailed verification-gate order and conditional handling of task metadata and differential applicability.
- `verification_class_diagram.drawio` — three-page UML class diagram. It preserves exact class names (including private underscore-prefixed names), attributes, and methods from the Python source; module-level gate functions are listed separately because they are not class methods.

## Notes on interpretation

- The **locked pytest suite remains the baseline**. Strict benchmark verification adds blocking checks; mypy, radon, and general security diagnostics remain advisory.
- PBT, metamorphic, and specification-gap probes run only when supported by explicit task metadata or an unambiguous contract. They are not inferred from type hints alone.
- Differential testing applies only to supported callable tasks with trusted reference metadata and usable example inputs. The reference runs separately; the candidate worker receives generated inputs, not the reference source or expected outputs. An unavailable configured gate is **UNVERIFIED**, not PASS, and fails closed in strict benchmark mode.
- The diagrams are descriptive documentation, not a claim that every task exercises every optional gate. See `../BENCHMARKS.md` for the measured coverage, acceptance impact, mutation check, and limitations.
