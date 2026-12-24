"""Build and audit the offline Venture Atlas release with the Python standard library."""

import argparse
import base64
import csv
import datetime
import hashlib
import json
import re
import zlib
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
HTML = ROOT / "VentureAtlas.html"
TEMPLATE = ROOT / "src" / "template.html"
DATA = ROOT / "data"
MARKER = "PACKED_DATA"
START = datetime.date(2024, 12, 23)
END = datetime.date(2026, 12, 23)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_data():
    """Preserve the featured order within each collection."""
    files = [DATA / "explore.jsonl", *sorted(DATA.glob("formations-*.jsonl")),
             DATA / "lead-review.jsonl"]
    rows = []
    for path in files:
        with path.open(encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, 1):
                record = json.loads(line)
                kind = ("lead-review" if record.get("lead") else
                        "formations" if record.get("form") else "explore")
                require(path.stem.startswith(kind), f"Misfiled record at {path}:{line_number}")
                rows.append(record)
    return rows


def template():
    text = TEMPLATE.read_text(encoding="utf-8")
    require(text.count(MARKER) == 1, "Template needs exactly one data marker")
    return text


def render(rows):
    raw = json.dumps(rows, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    raw = raw.replace("<", r"\u003c").replace(">", r"\u003e")
    packed = base64.b64encode(zlib.compress(raw.encode(), level=6)).decode("ascii")
    return template().replace(MARKER, packed)


def unpack(text):
    before, after = template().split(MARKER)
    require(text.startswith(before) and text.endswith(after), "Stale HTML template")
    packed = text[len(before):len(text) - len(after)]
    return json.loads(zlib.decompress(base64.b64decode(packed, validate=True)))


def check_date(row):
    when = row.get("inc") if row.get("form") else row.get("exact") or str(row["y"])
    require(when and when[:4] == str(row["y"]), f"Year mismatch for {row['id']}")
    if len(when) == 4:
        require(when in {"2025", "2026"}, f"Ambiguous founding year for {row['id']}")
    else:
        day = datetime.date.fromisoformat(when + ("-01" if len(when) == 7 else ""))
        require(START <= day <= END, f"Date outside the window for {row['id']}")


def check_rows(rows):
    index = {x["id"]: x for x in rows}
    require(len(rows) == len(index), "Duplicate record ID")
    for x in rows:
        key = x["id"]
        require(x["n"] and x["co"] and x["u"] and x["s"], f"Incomplete record {key}")
        for name in ("u", "w", "proof", "reg", "targeturl", "filingRef"):
            if x.get(name):
                link = urlsplit(x[name])
                require(link.scheme in ("https", "http") and link.netloc, f"Bad {name} in {key}")
        if not x.get("lead"):
            check_date(x)
            if x.get("auditid"):
                require(index[x["auditid"]].get("target") == key, f"Missing review for {key}")
            continue
        linked = x["review"] in ("Founding year", "Already listed", "Legal date only")
        require(linked == bool(x.get("target")), f"Review link mismatch for {key}")
        if linked:
            target = index[x["target"]]
            require(target.get("auditid") == key and target["u"] == x["targeturl"]
                    and target["n"] == x["targetname"], f"Stale link for {key}")
            require(bool(target.get("form")) == (x["review"] == "Legal date only"),
                    f"Wrong collection for {key}")
        if x.get("recheck"):
            require(x.get("again") and x.get("beforeRecheck") == "Unresolved",
                    f"Incorrect review history for {key}")
            require(x.get("repeatCount", 0) <= x.get("filingCount", 0), f"Filing count for {key}")
            if x.get("repeatYear"):
                require(x.get("filingRef") and x.get("filingLabel") and x.get("repeatCount"),
                        f"Missing Form D evidence for {key}")
                require(x["repeatYear"] != "Conflicting years" or x["review"] == "Date conflict",
                        f"Conflicting year in {key}")
        if x.get("again"):
            require(x["screen"] and x["previous"] and x["method"], f"Missing checks for {key}")
            if x.get("sale") and x["sale"][:4] < str(x["y"]):
                require(x["review"] == "Date conflict", f"Earlier sale for {key}")


def selections(rows):
    return {
        "Additions": [x for x in rows if x.get("added") and not x.get("form") and not x.get("lead")],
        "Lead-Review": [x for x in rows if x.get("lead") == 1],
        "Recheck": [x for x in rows if x.get("recheck")],
        "Followup": [x for x in rows if x.get("again")],
    }


def check_exports(rows):
    fields = {"Source URL": "u", "Corroborating URL": "proof", "Secondary URL": "reg",
              "Review decision": "review", "Review evidence": "note", "Matched ID": "target",
              "Prior outcome": "previous", "Verification checks": "screen", "Evidence used": "method",
              "Before latest review": "beforeRecheck", "Related filing URL": "filingRef",
              "Comparison of legal years": "repeatYear", "Related filing": "filingLabel"}
    for name, selected in selections(rows).items():
        file = ROOT / f"VentureAtlas-{name}.csv"
        with file.open(encoding="utf-8-sig", newline="") as stream:
            exported = list(csv.DictReader(stream))
        require([r["Profile ID"] for r in exported] == [x["id"] for x in selected],
                f"Missing or reordered IDs in {file.name}")
        for r, x in zip(exported, selected):
            for label, attr in fields.items():
                require(r[label] == x.get(attr, ""), f"{file.name} mismatch for {x['id']} in {label}")
            require(not any(re.match(r"^\s*[=+@-]", v) for v in r.values()), f"Unsafe cell in {file.name}")
        print(f"{file.name} matches {len(selected):,} records")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("build", "check"))
    args = parser.parse_args()
    rows = read_data()
    check_rows(rows)
    if args.command == "build":
        html = render(rows)
        require(unpack(html) == rows, "Failed to round-trip the generated page")
        HTML.write_bytes(html.encode())
    else:
        require(unpack(HTML.read_text(encoding="utf-8")) == rows, "Stale embedded database")
        check_exports(rows)
    counts = Counter("reviews" if x.get("lead") else "formations" if x.get("form")
                     else "explore" for x in rows)
    print(dict(counts))
    print(hashlib.sha256(HTML.read_bytes()).hexdigest(), HTML.name)


if __name__ == "__main__":
    main()
