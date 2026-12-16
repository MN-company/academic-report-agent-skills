# Academic Report Agent Skills

Five modular, portable agent skills for academic essays, research reports and case studies across disciplines. They support planning, critical reasoning, evidence-based writing, referencing and pre-submission review.

| Skill | Purpose |
|---|---|
| [academic-report-orchestrator](skills/academic-report-orchestrator/SKILL.md) | Interpret the brief, plan an argument and coordinate work |
| [critical-evidence-analysis](skills/critical-evidence-analysis/SKILL.md) | Evaluate sources, evidence, methods and competing explanations |
| [academic-report-writing](skills/academic-report-writing/SKILL.md) | Draft and edit clear, analytical academic prose |
| [hfarm-harvard-referencing](skills/hfarm-harvard-referencing/SKILL.md) | Apply the H-FARM College variant of Harvard referencing when required |
| [academic-report-review](skills/academic-report-review/SKILL.md) | Audit compliance, evidence, reasoning and presentation |

## Install

Clone this repository and copy the individual skill folders from `skills/` into the skill directory supported by your agent. For agents using a repository-local `.agents/skills/` directory, copy the five folders there. Keep each SKILL.md and its references together. Other agents may use different installation conventions.

```sh
git clone https://github.com/MN-company/academic-report-agent-skills.git
```

No external service, credentials or runtime dependency is required to read these instructions. An agent needs access to the actual assignment and evidence to perform verification.

## Invoke

> Use academic-report-orchestrator and its companion skills to plan and review my academic report. Start with the actual assignment brief and rubric. Evaluate competing explanations, maintain a claim-level evidence ledger, and flag unsupported claims. Apply the required referencing style and conduct a critical final review. Follow my institution's AI-use rules.

For an existing draft, invoke the writing and review skills directly. Use the H-FARM referencing module only when its variant is applicable.

## Design

The brief and institutional rules take precedence. No company, subject area, technical solution, conclusion, or target grade is assumed. The skills distinguish evidence, interpretation and unknowns. Review cannot guarantee grades or institutional approval.

See [SOURCE-MAP.md](SOURCE-MAP.md) for provenance and [TEST-CASES.md](TEST-CASES.md) for proposed acceptance tests. These tests are not results of external agent evaluations.

This is an independent, unofficial instructional adaptation. Original educational handouts are not redistributed. The source institutions are not affiliated with or endorsing this repository. No redistribution licence for the source handouts has been assumed.
