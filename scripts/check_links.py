import re, glob, os, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = glob.glob(os.path.join(root, "**", "*.md"), recursive=True)
text = {f: open(f, encoding="utf-8").read() for f in files}
base = lambda f: os.path.basename(f)

errors = []

# 1. Arithmetic of written products
prods = 0
for f, t in text.items():
    for a, b, c in re.findall(r"(\d)\s*[×x*]\s*(\d)\s*=\s*(\d+)", t):
        prods += 1
        if int(a) * int(b) != int(c):
            errors.append(f"{base(f)}: {a}x{b} is not {c}")

# 2. Policy clauses defined in the five policy files
clause = re.compile(r"\bP-\d{2}\.\d+\b")
defined = set()
for f, t in text.items():
    if re.match(r"\d\d-.*policy", base(f)):
        defined |= set(clause.findall(t))

# 3. Dynamic risk count from risk-register.md
expected_risks = set()
for f, t in text.items():
    if "risk-register" in base(f):
        expected_risks |= set(re.findall(r"\bR-\d{2}\b", t))

# 4. Traceability: per risk, collect linked IDs from its table rows
links = {}
for f, t in text.items():
    if "traceability" in base(f):
        for line in t.splitlines():
            if "|" not in line:
                continue
            risks = re.findall(r"\bR-\d{2}\b", line)
            for r in risks:
                d = links.setdefault(r, {"C": set(), "G": set(), "A": set(), "P": set()})
                d["C"] |= set(re.findall(r"\bC-\d{2}\b", line))
                d["G"] |= set(re.findall(r"\bG-\d{2}\b", line))
                d["A"] |= set(re.findall(r"\bA-\d{2}\b", line))
                d["P"] |= set(clause.findall(line))

cited = set()
for r in sorted(links):
    for k in "CGAP":
        if not links[r][k]:
            errors.append(f"{r}: no {k} link in traceability matrix")
    cited |= links[r]["P"]

for p in sorted(cited - defined):
    errors.append(f"{p} cited in traceability but not defined in a policy file")
for p in sorted(defined - cited):
    errors.append(f"{p} defined but never cited in traceability")

if len(links) != len(expected_risks):
    errors.append(f"risks in traceability ({len(links)}) != risks in risk-register ({len(expected_risks)})")

print(f"products checked: {prods}")
print(f"risks in traceability: {len(links)} (expected {len(expected_risks)})")
print(f"policy clauses defined: {len(defined)}; cited: {len(cited)}")

if errors:
    print("❌ CI GATE FAILED: Link & Arithmetic Check")
    for e in errors:
        print(f" - {e}")
    sys.exit(1)

print("done")
