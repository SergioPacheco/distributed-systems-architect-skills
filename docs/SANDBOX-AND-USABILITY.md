# Sandbox and usability guide

## Find a skill

```bash
python3 scripts/skillkit.py search "worker recovery"
python3 scripts/skillkit.py list --capability CAP-06
python3 scripts/skillkit.py show nfr-to-architecture-mapping
```

Search ranks name/description matches, handles common plurals and returns up to twelve candidates. `show` exposes the entry point, usage contract, evaluation status and related local workflows. Navigation alternatives are not exact replacements for missing upstream procedures.

## Prepare a real task

```bash
python3 scripts/skillkit.py prepare design-worker-recovery   --context my-problem.md --output work/recovery-review-v1
```

This copies the whole selected folder into the task's `.kiro/skills/`, writes task/context files and includes an appropriate output template. It does not invoke an agent, approve a design or change your existing Kiro settings. Existing output directories are rejected. Give the prepared task and context to your chosen agent.

## Inspect and fill an artifact contract

```bash
python3 skills/design-worker-recovery/scripts/artifact.py describe
python3 skills/design-worker-recovery/scripts/artifact.py init   --title "Recovery review" --output artifacts/recovery-v1.json --seed-rows
python3 skills/design-worker-recovery/scripts/artifact.py validate   --input artifacts/recovery-v1.json --report artifacts/recovery-v1-check.json
```

Seeded rows expose every column with UNKNOWN values rather than inventing answers. Ordinary validation checks shape; the report also lists strict completeness issues. Strict success is not domain approval or evidence authentication.

## Selectively copy skills for Kiro

Preview first:

```bash
python3 scripts/skillkit.py install --target ~/.kiro/skills   --profile core-discovery
```

Add `--apply` only when you want the copy performed. Alternatively select names with `--skills`. The command refuses existing skill-folder collisions, preserves licenses/resources, and records a receipt under the chosen target. It does not edit agents, MCP servers, credentials or permissions. Installation was tested only against disposable directories; actual Kiro IDE/CLI discovery and activation remain untested. Workspace `.kiro/skills` is another explicit target.

## Create a reproducible sandbox

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/run_skill_sandbox.py --output /tmp/architect-lab-v1
```

The command creates 87 filesystem-separated cases by default, each with a copied skill, synthetic Java/SQL/docs/events/telemetry, a tiny Python regression fixture, and three task prompts. For a small run add `--skills architecture-review design-worker-recovery`. Output paths must be fresh. This is not a security sandbox: do not run untrusted code or production actions because it is called a sandbox.

An agent or manual reviewer applies TASK.md, MISSING-INFORMATION.md and COUNTEREXAMPLE.md inside each workspace. The harness does not automatically execute those behavioral tasks. Preserve source JSON/Markdown and actual command results. For bug/TDD tasks, change only that disposable fixture. For separate missing-input tasks, do not silently reuse the normal-case facts.

Collect results into a new revision directory:

```bash
python3 scripts/summarize_skill_sandbox.py --lab /tmp/architect-lab-v1   --output evaluations/results/my-reviewed-run
```

The collector checks completion and substantive artifact shape, not architectural truth. Record authorship, limitations and a separate domain assessment. Do not present agent self-reports as independent verification.

## Reproduce repository checks

```bash
python3 scripts/validate_catalog.py
python3 scripts/check_artifact_bundles.py
python3 -m unittest discover -s tests -v
```

Python 3.9+ and PyYAML are needed for repository validation/sandbox metadata. Standalone artifact scripts and skillkit use the standard library. The diagnosis shell helper requires Bash 4+ and a project-provided npm test runner; fixture regression tests replace npm locally and do not install packages. The Java template and TypeScript reference example are not compiled by these checks.

## Provenance after usability adjustments

Sixty imported skill entry points are now intentional adaptations. Their pinned originals remain in vendor/upstream-snapshots; UPSTREAM.json retains original hashes, catalog/adaptations.json records current hashes and reasons, and catalog/local-support.json tracks portable support files. Original repository content remains separately tracked. The validator checks these distinctions rather than relabeling changed imports as unmodified.
