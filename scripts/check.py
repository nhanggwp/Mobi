"""Validate site/questions.json before deploying."""
import json
import pathlib

site = pathlib.Path(__file__).resolve().parent.parent / "site"
qs = json.loads((site / "questions.json").read_text(encoding="utf-8"))
errors = []
for i, q in enumerate(qs, 1):
    if q["n"] != i:
        errors.append(f"#{i}: wrong number {q['n']}")
    if q["ch"] not in range(1, 9):
        errors.append(f"#{i}: bad chapter")
    if len(q["o"]) != 4 or len(q["e"]) != 4 or not all(s.strip() for s in q["o"] + q["e"]):
        errors.append(f"#{i}: needs 4 options and 4 explanations")
    if q["a"] not in range(4):
        errors.append(f"#{i}: bad answer")
    for k in ("img", "fig"):
        if k in q and not (site / q[k]).is_file():
            errors.append(f"#{i}: missing image {q[k]}")
    if "fig" in q and not q.get("cap", "").strip():
        errors.append(f"#{i}: figure needs a caption")
if errors:
    raise SystemExit("\n".join(errors))
print(f"OK: {len(qs)} questions")
