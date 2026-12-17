"""Structural and arithmetic checks only. Behaviour requires independent runs."""
from pathlib import Path
import re
workflow = Path("skills/academic-report-orchestrator/references/workflow.md").read_text()
assert len(list(Path("skills").glob("*/SKILL.md"))) == 5
keys = Path("tests/key.txt").read_text().splitlines()[1:]
assert [line[0] for line in keys] == list("ABCDEF")
assert all(len(line.split("|")) == 6 for line in keys)
assert re.findall(r"^([A-F])\. ", Path("tests/prompts.md").read_text(), re.M) == list("ABCDEF")
rules = 30000 - 4000
recurring = 48000 - 18000
assert (rules, recurring-10000, recurring-10000-rules, recurring-rules) == (26000,20000,-6000,4000)
print("Structure and investment fixture OK")
assert "Read a rubric across bands" in workflow
assert not re.search(r"HFARM\d{3}|\b3,?200\b",Path("chatgpt/academic-report/SKILL.md").read_text())
from decimal import Decimal
from math import ceil, floor

def limits(target, percentage):
    delta = Decimal(target) * Decimal(str(percentage)) / 100
    return ceil(target-delta), floor(target+delta)

for target, pct, expected in [(3200,10,(2880,3520)),(600,5,(570,630)),(301,2.5,(294,308)),(999,0,(999,999))]:
    assert limits(target,pct) == expected
for target in range(1,1001):
    for pct in (0,1,5,10,15,20):
        lo,hi = limits(target,pct)
        assert 100*(lo-1) < target*(100-pct) <= 100*lo
        assert 100*hi <= target*(100+pct) < 100*(hi+1)
print("Word-limit reference arithmetic OK")
