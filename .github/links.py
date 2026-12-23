"""Both languages must have the same sections and situations, and no link inside a page may be broken."""
import pathlib
import re
import sys

bad, counts = [], []
for name in ("README.md", "README.fr.md"):
    text = pathlib.Path(name).read_text(encoding="utf-8")
    slugs = {re.sub(r"[^\w\- ]", "", t.lower()).replace(" ", "-") for t in re.findall(r"^## (.+)$", text, re.M)}
    bad += [f"{name}: #{a} goes nowhere" for a in re.findall(r"\]\(#(.+?)\)", text) if a not in slugs]
    counts.append((text.count("\n## "), text.count("<details>"), text.count("</details>"), text.count("- [ ]")))
if counts[0] != counts[1]:
    bad.append(f"the two languages are different: {counts}")
print(len(counts), "languages checked")
sys.exit("\n".join(bad) or 0)
