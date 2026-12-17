import re, glob, os, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(root, "index.html"), encoding="utf-8").read()

# viewer: clause -> risks
v = {}
for cid, risks in re.findall(
    r'\["(P-\d{2}\.\d+)","[^"]*","[^"]*",\[([^\]]*)\]\]', html
):
    v[cid] = set(re.findall(r"R-\d{2}", risks))

# markdown: (risk, clause) pairs from traceability rows
md_pairs = set()
for f in glob.glob(os.path.join(root, "**", "*traceability*.md"), recursive=True):
    for line in open(f, encoding="utf-8").read().splitlines():
        if "|" not in line:
            continue
        rs = re.findall(r"\bR-\d{2}\b", line)
        ps = re.findall(r"\bP-\d{2}\.\d+\b", line)
        md_pairs |= {(r, p) for r in rs for p in ps}
v_pairs = {(r, c) for c, rs in v.items() for r in rs}

# dynamic expected clause count from policy files
defined_clauses = set()
for f in glob.glob(os.path.join(root, "03-policies", "*.md")):
    defined_clauses |= set(re.findall(r"\bP-\d{2}\.\d+\b", open(f, encoding="utf-8").read()))

errors = []
if len(v) != len(defined_clauses):
    errors.append(f"viewer clauses ({len(v)}) != defined policy clauses ({len(defined_clauses)})")
for r, c in sorted(md_pairs - v_pairs):
    errors.append(f"in markdown, not in viewer: {r} -> {c}")
for r, c in sorted(v_pairs - md_pairs):
    errors.append(f"in viewer, not in markdown: {r} -> {c}")
if len(md_pairs) == 0 or len(v_pairs) == 0:
    errors.append("zero pairs compared")

print(f"viewer clauses: {len(v)} (expected {len(defined_clauses)})")
print(f"pairs: markdown {len(md_pairs)}, viewer {len(v_pairs)}")

if errors:
    print("❌ CI GATE FAILED: Viewer Sync Check")
    for e in errors:
        print(f" - {e}")
    sys.exit(1)

print("done")
