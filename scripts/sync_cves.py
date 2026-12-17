import urllib.request
import json
import os
import datetime
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "00-threats")
OUT_FILE = os.path.join(OUT_DIR, "live-kev-watch.md")

KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

# Strictly scoped to ApexSaaS's actual stack -> mapped to existing Risk & Control IDs
STACK_RULES = [
    {"keywords": ["amazon", "aws", "s3", "ec2"], "risk": "R-12", "control": "C-11"},
    {"keywords": ["postgresql", "postgres"], "risk": "R-05", "control": "C-03"},
    {"keywords": ["github"], "risk": "R-01", "control": "C-01"},
    {"keywords": ["slack"], "risk": "R-10", "control": "C-09"},
    {"keywords": ["google chrome", "google workspace"], "risk": "R-03", "control": "C-07"},
    {"keywords": ["zoom"], "risk": "R-13", "control": "C-12"},
    {"keywords": ["linux", "ubuntu", "debian", "kernel"], "risk": "R-03", "control": "C-07"},
]

def match_stack(vendor, product, vuln_name):
    blob = f"{vendor} {product} {vuln_name}".lower()
    for rule in STACK_RULES:
        if any(kw in blob for kw in rule["keywords"]):
            return rule
    return None

def sync_kev():
    req = urllib.request.Request(KEV_URL, headers={"User-Agent": "ApexSaaS-GRC-Sync/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"❌ Failed to fetch CISA KEV feed: {e}")
        sys.exit(1)

    catalog_ver = payload.get("catalogVersion", "unknown")
    vulnerabilities = payload.get("vulnerabilities", [])
    cutoff = datetime.date.today() - datetime.timedelta(days=120)
    matches = []

    for v in vulnerabilities:
        date_added_str = v.get("dateAdded", "1970-01-01")
        try:
            date_added = datetime.date.fromisoformat(date_added_str)
        except ValueError:
            continue

        if date_added < cutoff:
            continue

        rule = match_stack(
            v.get("vendorProject", ""),
            v.get("product", ""),
            v.get("vulnerabilityName", "")
        )
        if rule:
            matches.append({
                "cve": v.get("cveID", "N/A"),
                "date_added": date_added_str,
                "due_date": v.get("dueDate", "N/A"),
                "vendor": v.get("vendorProject", "N/A"),
                "product": v.get("product", "N/A"),
                "ransomware": v.get("knownRansomwareCampaignUse", "Unknown"),
                "risk": rule["risk"],
                "control": rule["control"],
            })

    matches.sort(key=lambda x: x["date_added"], reverse=True)
    os.makedirs(OUT_DIR, exist_ok=True)
    today_str = datetime.date.today().isoformat()

    lines = [
        "# Live Threat Intelligence Watch (CISA KEV Stack Filter)",
        "",
        f"- **Source Feed:** CISA Known Exploited Vulnerabilities (Catalog `{catalog_ver}`)",
        f"- **Last Synced (UTC):** `{today_str}`",
        "- **Filter Window:** Last 120 days · Strictly scoped to ApexSaaS Stack (`AWS`, `PostgreSQL`, `GitHub`, `Slack`, `Google`, `Zoom`, `Linux`)",
        f"- **Active Stack Matches:** `{len(matches)}`",
        "",
        "| CVE ID | Date Added | Vendor / Product | Linked Risk | Linked Control | CISA Due Date | Ransomware |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    if matches:
        for m in matches:
            lines.append(
                f"| **{m['cve']}** | {m['date_added']} | {m['vendor']} — {m['product']} | {m['risk']} | {m['control']} | {m['due_date']} | {m['ransomware']} |"
            )
    else:
        lines.append("| *None* | — | No new CISA KEV entries matched ApexSaaS's stack in the last 120 days | — | — | — | — |")

    lines.append("")
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    json_dir = os.path.join(ROOT, "data")
    os.makedirs(json_dir, exist_ok=True)
    with open(os.path.join(json_dir, "live_cves.json"), "w", encoding="utf-8") as jf:
        json.dump({"catalog_version": catalog_ver, "synced_utc": today_str, "matches": matches}, jf, indent=2)

    print(f"✅ Synced CISA KEV ({catalog_ver}): {len(matches)} matches written to 00-threats/live-kev-watch.md & data/live_cves.json")

if __name__ == "__main__":
    sync_kev()
