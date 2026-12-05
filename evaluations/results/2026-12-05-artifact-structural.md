# Artifact suite structural verification — 2026-12-05

Executed locally:

- `python3 scripts/validate_catalog.py`: passed.
- `python3 scripts/check_artifact_bundles.py`: passed for all 22 standalone artifact bundles and their rendered examples.
- `python3 -m unittest discover -s tests -v`: 30 tests passed, including per-bundle subprocess checks for all 22 copied folders.
- `python3 scripts/generate_example_case.py --output-dir examples/artifact-case`: built 22 example documents plus case navigation and index.
- Each new SKILL.md passed the skill-creator structural validator.

Tests exercise artifact structure, preservation of existing outputs, status/evidence consistency, negative fixtures, deterministic rendering, source hashing and Mermaid input boundaries. They do not prove architecture correctness, authenticate supplied evidence, compile the Java template, activate Kiro, or run application/provider/infrastructure/production tests.

See the separately recorded [fictional domain exercises](artifact-lifecycle-2026-12-05/README.md).
