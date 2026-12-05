# Disposable skill sandbox

Run `python3 scripts/run_skill_sandbox.py --output /tmp/architect-lab-v1` from the repository root after installing development requirements. The output must be new. It creates a fixture and copied skill in each workspace, plus normal, missing-information and counterexample tasks. Use `--skills <name> ...` for a smaller set.

The script performs local structural smoke checks only. It does not invoke a model, execute a real application, install tools, contact external services or enforce OS/network isolation. An agent/manual reviewer must apply each task and preserve actual outputs and commands. Do not equate copied files or passing metadata with behavior validation.

Collect completed task artifacts with `python3 scripts/summarize_skill_sandbox.py --lab /tmp/architect-lab-v1 --output evaluations/results/<new-run>`. The collector rejects incomplete task sets and missing substantive native artifacts, preserves existing result directories, and does not grade semantic quality. Record actual model/runner/version and review method separately.

See [the usability guide](../docs/SANDBOX-AND-USABILITY.md) and [the recorded run](../evaluations/results/skill-sandbox-2026-12-05/README.md).
