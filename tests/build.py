"""Rebuild or check the portable edition. Run from repository root."""
from pathlib import Path
import sys
out = Path("chatgpt/academic-report/SKILL.md")
header = out.read_text().split("## Module 1:")[0].replace("initial published revision", "current working tree")
parts = []
for name in ("academic-report-orchestrator", "critical-evidence-analysis", "academic-report-writing", "hfarm-harvard-referencing", "academic-report-review"):
    folder = Path("skills") / name
    skill = folder / "SKILL.md"
    refs = sorted((folder / "references").glob("*.md"))
    if not refs or any(str(p.relative_to(folder)) not in skill.read_text() for p in refs):
        raise SystemExit(f"Unlinked references in {folder}")
    for path in [skill, *refs]:
        body = path.read_text().strip()
        if path == skill:
            _, meta, body = body.split("---", 2)
            if f"name: {name}\n" not in meta:
                raise SystemExit(f"Wrong name in {path}")
        parts.append(f"## Module {len(parts)+1}: {path.as_posix()}\n\n{body.strip()}\n")
result = header + "\n".join(parts)
if "--check" in sys.argv:
    if result != out.read_text():
        raise SystemExit("Portable edition is stale")
else:
    out.write_text(result)
