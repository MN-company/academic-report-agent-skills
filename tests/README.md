# Rubric transfer checks

Read prompts.md without the key. Run one fresh context per edition on the same model with the same prompts, no browsing and no prior transcript. Include the same task constraints in every arm. Use the previous portable edition at 041e985, the new portable edition and the five new modules with their references. Have another context score the anonymised responses with key.txt. A point indicates coverage, not academic quality or a predicted mark. Inspect every omission before drawing conclusions.

The cases vary audience, discipline, deliverable and permitted help. Numbers belong to fixtures only. The rubric comparison method is intended to adapt when the user's table has different dimensions or boundaries.

From the project root run:

    python3 tests/build.py --check
    python3 tests/check.py

Run python3 tests/build.py after changing modules. CI checks content consistency, fixture structure and reference arithmetic. It does not evaluate model behaviour. The numerical tests exercise a reference calculation, not the model's ability to decide which limits apply.

## Exploratory run, 17 December 2026

One isolated Codex session per arm, same inherited model (exact build and sampling parameters unavailable). A separate model context received anonymised outputs and scored the six checks in each row. Previous portable 36/36, new modules 36/36, new portable 35/36. On D the latter reported “633, three over” and advised cutting repetition without explicitly specifying the minimum cut. Counting the implied remedy would give a tie. Small synthetic sample with a ceiling effect. No demonstrated performance gain or grade prediction. An earlier course-specific prototype is excluded because it had extra course information.
