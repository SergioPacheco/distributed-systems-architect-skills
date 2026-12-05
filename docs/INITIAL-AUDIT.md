# Initial static audit — 2026-12-05

## Scope and evidence

Baseline: 34 skill folders at a6067f1c9edc90b24acae08b081e50deb48a7492. Static inspection covered skill frontmatter, section structure, file integrity, relative Markdown links, thematic responsibility mapping, and selected instruction conflicts. No model behavior, Kiro activation, bundled executable, or production workload was tested. This is a structural and thematic audit, not a line-by-line technical certification.

## Findings and disposition

| ID | Evidence | Impact | Disposition |
|---|---|---|---|
| AUD-01 | systematic-debugging refers to superpowers:test-driven-development, absent from the initial collection | Required workflow cannot be fully followed from this collection | Import the complete test-driven-development folder at the same pinned upstream revision; deeper references still need review |
| AUD-02 | Architecture skills refer to API versioning, backward compatibility, architecture review preparation and other absent skills | Missing navigation targets and incomplete workflow support | Import the remaining 25 anilamar skill folders at the existing pinned revision; retain external references in the registry |
| AUD-03 | architecture-decision-framework says to create a service only if at least four checklist answers are yes | An arbitrary threshold may overrule a valid isolation or ownership requirement | Preserve original; document that this is a heuristic and requires explicit case-specific justification |
| AUD-04 | architecture-review describes mandatory pre-merge review and a merge scorecard | Can impose disproportionate work or imply universal approval authority | Preserve original; local selection guidance requires proportionality and explicit decision rights |
| AUD-05 | 11 imadnan4 skills contain when_to_use outside the standard fields listed in the Kiro guide | Strict host compatibility is unverified | Record extra fields; do not strip imports silently; test parsing in the target Kiro version before claiming compatibility |
| AUD-06 | Multiple skills overlap in security, capacity, decisions and review | Potential contradictory guidance and duplicate work | Map capability ownership and load only selected skills; detailed output ownership remains open |
| AUD-07 | Instructions reference skills outside all three imported source bundles | Catalog cannot promise a closed dependency graph | Record known references and keep them external; do not invent missing instructions |
| AUD-08 | Original files have provenance, but validation was not reproducible in-repository | Later changes could invalidate integrity claims | Add runnable catalog/provenance checks and negative tests |
| AUD-09 | No explicit license found in eralmansouri checkout a0cad2c8755eccea344e4867d83a11e6d3652e69 | Redistribution permission is not established by public availability | Record as reference only in this batch; original workflows can fill the same responsibilities |

## Resulting inventory

60 skills: 45 from anilamar, 11 from imadnan4, and 4 from Superpowers. Imported content is unchanged. The additional imports improve breadth and resolve some references; they are not evidence of full lifecycle coverage.

## Limits and next action

All CAP-01–16 statuses remain partial. Registry reference extraction recognizes selected patterns and a curated external list, and can miss unquoted or dynamically named dependencies. Complete output ownership, conflict review, behavioral evaluations, and Kiro smoke tests remain open. Prioritize professional workflow gaps before adding more pattern catalogs.
