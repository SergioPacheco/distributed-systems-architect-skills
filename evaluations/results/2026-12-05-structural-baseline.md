# Structural baseline — 2026-12-05

Executed locally with Python 3 and PyYAML available:

- `python3 scripts/validate_catalog.py`: PASS.
- `python3 -m unittest discover -s tests -v`: 6 tests passed.

Checks cover metadata, inventory, capability mapping, imported content hashes, and relative Markdown links. Negative fixtures cover tampered content, unknown skills, unjustified evaluated coverage, path escape, and untracked imported files.

Not executed: behavioral skill evaluations, bundled upstream scripts, Kiro IDE/CLI activation, installation, production tests. External reference detection is partial and is not a full dependency solver. Static metadata acceptance does not prove Kiro compatibility.
