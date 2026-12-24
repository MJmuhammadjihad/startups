"""Check the latest queue, related SEC evidence and optionally local EDGAR indexes."""

import argparse
import csv
import datetime
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atlas import ROOT, read_data, require

BASE = "c7223d276a581219e43aa6999cc8c83b4d647eed"
RESEARCH = ROOT / "research"


def previous_rows():
    import json
    contents = subprocess.check_output(
        ["git", "show", BASE + ":data/lead-review.jsonl"], cwd=ROOT
    )
    return [json.loads(line) for line in contents.splitlines()]


def quarterly_indexes(folder, records, related):
    """Compare nine unmodified SEC full-index files with the released accessions."""
    by_cik = {int(x["id"].split("d")[-1]): x for x in records}
    expected = {z["Accession"].replace("-", ""): (int(z["CIK"]), z["Filed"], z["Form"])
                for z in related}
    for cik, row in by_cik.items():
        accession = row["u"].split("/")[-2]
        require(accession not in expected, "Original filing repeated in related filings")
        expected[accession] = (cik, row["filed"], "D")
    actual = {}
    for year, quarter in [(2024, 4)] + [(y, q) for y in (2025, 2026) for q in range(1, 5)]:
        path = folder / f"{year}q{quarter}"
        with path.open(encoding="latin1") as index:
            for line in index:
                fields = line.rstrip().split("|")
                if len(fields) != 5 or not fields[0].isdigit():
                    continue
                cik, _, kind, day, file = fields
                if int(cik) in by_cik and day <= "2026-12-23":
                    actual[Path(file).stem.replace("-", "")] = (int(cik), day, kind)
    require(actual == expected, f"Master index differs by {len(set(actual.items()) ^ set(expected.items()))} entries")
    print(f"Matched {len(expected):,} primary and related SEC accessions")


def audit(args):
    rows = read_data()
    leads = [x for x in rows if x.get("lead")]
    recheck = [x for x in leads if x.get("recheck")]
    sec = {x["id"]: x for x in recheck if x["s"] == "sec"}
    require(len(recheck) == 1579 and len(sec) == 1477, "Review cohort changed")
    if args.baseline:
        before = previous_rows()
        require([x["id"] for x in leads] == [x["id"] for x in before], "Review IDs or order changed")
        require([x["id"] for x in recheck] == [x["id"] for x in before if x["review"] == "Unresolved"],
                "Recheck does not cover exactly the previous open leads")
        for old, new in zip(before, leads):
            if not new.get("recheck"):
                require(old == new, f"Changed closed review {new['id']}")
            else:
                require(all(old.get(k) == new.get(k) for k in ("id", "n", "u", "y", "co", "lead", "previous")),
                        f"Changed original evidence {new['id']}")
    with (RESEARCH / "related-filings.csv").open(encoding="utf-8", newline="") as stream:
        related = list(csv.DictReader(stream))
    require(len(related) == len({z["Accession"] for z in related}) == 560, "Related filing count or duplicate")
    grouped = defaultdict(list)
    for z in related:
        key, acc, cik = z["Profile ID"], z["Accession"], z["CIK"]
        require(key in sec and int(key.split("d")[-1]) == int(cik), f"Incorrect issuer {key}")
        require(re.fullmatch(r"\d{10}-\d{2}-\d{6}", acc), f"Invalid accession {acc}")
        require(datetime.date.fromisoformat(z["Filed"]) <= datetime.date(2026, 12, 23), "Later filing")
        require(z["Filing index"] == f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-", "")}/{acc}-index.html',
                f"Incorrect filing link {acc}")
        require(bool(z["Incorporation year on D"]) == (z["Form"] in ("D", "D/A")),
                f"Missing or misplaced year {acc}")
        grouped[key].append(z)
    for key, x in sec.items():
        filings = grouped.get(key, [])
        require(x.get("filingCount", 0) == len(filings), f"Filing total for {key}")
        notices = [z for z in filings if z["Form"] in ("D", "D/A")]
        require(len(notices) == x.get("repeatCount", 0), f"Form D count for {key}")
        if notices:
            other = [z for z in notices if z["Incorporation year on D"] != str(x["y"])]
            label = "Conflicting years" if other else "Same year"
            require(label == x["repeatYear"], f"Wrong comparison for {key}")
            require(x["filingRef"] in {z["Filing index"] for z in other or notices}, f"Wrong evidence for {key}")
    if args.indexes:
        quarterly_indexes(args.indexes, sec.values(), related)
    print(f"Checked {len(recheck):,} reviews and {len(related):,} filings for {len(grouped):,} issuers")
    print(dict(Counter(x["review"] for x in recheck)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", action="store_true", help="Compare with the previous Git release")
    parser.add_argument("--indexes", type=Path, help="Directory of SEC master indexes named 2024q4 to 2026q4")
    audit(parser.parse_args())
