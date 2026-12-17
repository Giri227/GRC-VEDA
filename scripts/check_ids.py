import re, glob, os, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
home = {
    "F": "fact-sheet.md",
    "R": "risk-register.md",
    "C": "control-assessment.md",
    "G": "control-assessment.md",
    "A": "cap-tracker.md",
}
texts = {
    os.path.basename(p): open(p, encoding="utf-8").read()
    for p in glob.glob(os.path.join(root, "**", "*.md"), recursive=True)
}
pat = re.compile(r"\b([FRCGA])-(\d{2})\b")
defined = {
    k: {n for l, n in pat.findall(texts.get(f, "")) if l == k}
    for k, f in home.items()
}

errors = []
for name, t in sorted(texts.items()):
    for l, n in sorted(set(pat.findall(t))):
        if n not in defined[l]:
            errors.append(f"{name}: {l}-{n} not found in {home[l]}")

if errors:
    print("❌ CI GATE FAILED: ID & Orphan Check")
    for e in errors:
        print(f" - {e}")
    sys.exit(1)

print("done")
