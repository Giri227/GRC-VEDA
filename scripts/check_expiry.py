import re, glob, os, datetime, sys

# Dynamic path resolution for GitHub Actions compatibility
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
today = datetime.date.today()
errors = []

# Regex to find "Next Review Date: YYYY-MM-DD" or "Expiration Date: YYYY-MM-DD"
date_pattern = re.compile(r"(?:Next Review Date|Expiration Date):\*?\*?\s*(\d{4}-\d{2}-\d{2})")

# Scan Policies and Exceptions
for folder, file_pattern in [("03-policies", "*.md"), ("08-exceptions", "*.md")]:
    path = os.path.join(root, folder)
    if not os.path.exists(path):
        continue
    for filepath in glob.glob(os.path.join(path, file_pattern)):
        filename = os.path.basename(filepath)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            matches = date_pattern.findall(content)
            if matches:
                for date_str in matches:
                    try:
                        review_date = datetime.date.fromisoformat(date_str)
                        if review_date < today:
                            errors.append(f"EXPIRED: {folder}/{filename} was due on {date_str}")
                    except ValueError:
                        errors.append(f"INVALID DATE FORMAT in {folder}/{filename}: {date_str}")
            else:
                errors.append(f"MISSING DATE: {folder}/{filename} has no 'Next Review Date:' or 'Expiration Date:' header.")

if errors:
    print("❌ CI GATE FAILED: Expiry Checks")
    for err in errors:
        print(f" - {err}")
    sys.exit(1)
else:
    print("✅ CI GATE PASSED: All Markdown policies and exceptions are active.")
