# 🧰 Tools and sandbox

Run commands from the repository root. Python 3.9+ is required; repository validation and sandbox metadata also need PyYAML:

```bash
python3 -m pip install -r requirements-dev.txt
```

Standalone artifact scripts and `skillkit` use the standard library.

## 🔎 Find and prepare

```bash
python3 scripts/skillkit.py search "worker recovery"
python3 scripts/skillkit.py list --capability CAP-06
python3 scripts/skillkit.py show design-worker-recovery
python3 scripts/skillkit.py prepare design-worker-recovery \
  --context my-problem.md --output work/recovery-v1
```

Search returns up to twelve name/description matches. `show` reports paths, status and related workflows. `prepare` copies a complete skill folder, context, task and output template into a new directory. Give those files to your agent; preparation does not invoke it.

## 📦 Copy selected skills

```bash
python3 scripts/skillkit.py install --target /path/to/project/.kiro/skills \
  --profile core-discovery
```

This is a dry-run. Inspect the target and selection, then repeat with `--apply` to copy. Use `--skills name-a name-b` instead of a profile for an explicit list.

Existing skill folders cause refusal. Keep local customizations, references and licenses. A receipt records the copy. The command does not edit agents, MCP settings or permissions. **Kiro discovery/activation remains untested**; copying is not activation.

## 🧩 Create an artifact

```bash
python3 skills/design-worker-recovery/scripts/artifact.py describe
python3 skills/design-worker-recovery/scripts/artifact.py init \
  --title "Recovery review" --output artifacts/recovery-v1.json --seed-rows
python3 skills/design-worker-recovery/scripts/artifact.py validate \
  --input artifacts/recovery-v1.json --report artifacts/recovery-check.json
```

Fill the UNKNOWN fields with evidence, then validate with `--strict` and render. Existing outputs are preserved. See [the artifact guide](ARTIFACT-CONSTRUCTION.md) for rendering and bundles. Strict completeness does not establish technical correctness.

## 🧪 Prepare evaluation workspaces

```bash
python3 scripts/run_skill_sandbox.py --output /tmp/architect-lab-v1 \
  --skills architecture-review design-worker-recovery
```

Omit `--skills` to prepare all 87. Each directory gets a copied skill, synthetic fixture and normal/missing-information/counterexample tasks. An agent or reviewer must perform those tasks; the harness runs only local smoke checks.

Use a new output directory. Isolation is by folder, not an OS/network security boundary. Do not treat it as permission to execute untrusted code or access production.

Collect saved responses and artifacts:

```bash
python3 scripts/summarize_skill_sandbox.py --lab /tmp/architect-lab-v1 \
  --output evaluations/results/my-reviewed-run
```

The collector checks response presence and artifact structure. Add a separate domain review with authorship, evidence and limitations. Missing-information tasks must not borrow facts from other scenarios.

## ✅ Check the repository

```bash
python3 scripts/validate_catalog.py
python3 scripts/check_artifact_bundles.py
python3 -m unittest discover -s tests -q
```

The diagnosis helper additionally needs Bash 4+ and a project-provided npm test runner. Regression fixtures substitute a local fake runner. Java/TypeScript examples are not compiled by these checks.

[Current evidence](IMPLEMENTATION-STATUS.md) · [Sources and licenses](../THIRD_PARTY_NOTICES.md) · [Practitioner manual](PRACTITIONER-MANUAL.md)
