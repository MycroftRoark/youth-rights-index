"""Build or check the evidence download from this repository. Python 3.10+, standard library."""
import argparse
import csv
import hashlib
import io
import re
import zipfile
import source_checks
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
YOUTH = "GLI_Youth_Rights_2026.csv"
LEGAL = "GLI_Youth_Legal_2026.csv"
BOOK = "GLI_Youth_Rights_Index_2026.xlsx"
PREVIOUS = ROOT / "study-inputs/data"
CROSS = "work-ages.csv"
PACKAGE = ROOT / "evidence.zip"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def table(rows):
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    for row in rows:
        for x in row.values():
            require(not isinstance(x, str) or not x.lstrip().startswith(("=", "+", "@", "-")),
                    "Review spreadsheet text before publishing")
        writer.writerow(row)
    return buf.getvalue().encode("utf-8-sig")


def workbook():
    """Read stored cell values, resolving worksheet names through workbook relationships."""
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    rel = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
    result = {}
    with zipfile.ZipFile(ROOT / BOOK) as z:
        refs = {e.get("Id"): e.get("Target") for e in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        texts = ["".join(t.text or "" for t in item.iter(ns+"t"))
                 for item in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        for meta in ET.fromstring(z.read("xl/workbook.xml")).find(ns+"sheets"):
            name = meta.get("name")
            if name not in ("Youth Scores", "Youth Sources", "Attendance and Care", "Youth Digital Model"):
                continue
            target = refs[meta.get(rel+"id")]
            dest = result[name] = {}
            with z.open(target.lstrip("/") if target.startswith("/") else "xl/"+target) as f:
                for _, e in ET.iterparse(f, events=("end",)):
                    if e.tag == ns+"c":
                        kind, value = e.get("t"), e.findtext(ns+"v", "")
                        if kind == "s":
                            value = texts[int(value)]
                        elif kind == "inlineStr":
                            value = "".join(t.text or "" for t in e.iter(ns+"t"))
                        require(kind != "e", (name, e.get("r")))
                        if value:
                            dest[e.get("r")] = value
                        e.clear()
                    elif e.tag == ns+"row":
                        e.clear()
    return result


def key(r):
    return r["iso3"], r["facet_code"], r["activity"]


def totals(folder):
    legal = read(folder / LEGAL)
    main = {r["iso3"]: r for r in read(folder / YOUTH)}
    require(len(main) == 184 and len(legal) == len(set(map(key, legal))) == len(main)*25, "Row count")
    groups = defaultdict(list)
    for r in legal:
        groups[r["iso3"]].append(r)
    require(main.keys() == groups.keys(), "Jurisdiction keys")
    counts = {}
    for iso, rows in groups.items():
        facets = [r["facet_code"] for r in rows]
        require(len(facets) == 25 and len(set(facets)) == 24 and facets.count("SUPERVISION") == 2,
                (iso, "Activity split"))
        require(abs(sum(float(r["nominal_weight"]) for r in rows)-1) < 1e-9, (iso, "Nominal weights"))
        n = len({r["facet_code"] for r in rows if r["score"] != ""})
        require(all(0 <= float(r["coverage"]) <= 1 and
                    (r["score"] != "") == (float(r["coverage"]) > 0) for r in rows), (iso, "Missing score"))
        w = sum(float(r["nominal_weight"])*float(r["coverage"]) for r in rows)
        require(n == int(main[iso]["legal_facets_scored"]) and
                abs(w-float(main[iso]["weighted_legal_coverage"])) < 1e-9, (iso, "Coverage mismatch"))
        counts[iso] = (n, w)
    return main, legal, counts


def label(counts):
    return (f"{sum(n for n, _ in counts.values()):,} of {24*len(counts):,}",
            f"{sum(w for _, w in counts.values())/len(counts):.2%}")


def collect():
    past, raw, before = totals(PREVIOUS)
    current, legal, after = totals(ROOT)
    print("Original:", *label(before), "Revised:", *label(after))
    require(label(before) == ("4,196 of 4,416", "94.55%"), "Original snapshot")
    earlier = {key(r): r for r in raw}
    require(earlier.keys() == set(map(key, legal)), "Snapshot keys")
    changes = []
    for iso, row in current.items():
        fields = dict(iso3=iso, country=row["country"])
        for name, data, counts in [("original", past, before), ("revised", current, after)]:
            fields[name+"_facets"] = counts[iso][0]
            fields[name+"_coverage"] = round(counts[iso][1], 10)
            fields[name+"_score"] = data[iso]["youth_score"]
            fields[name+"_rank"] = data[iso]["youth_rank"]
        changes.append(fields)

    book = workbook()
    src = book["Youth Sources"]
    records, supporting = [], defaultdict(list)
    for i in sorted(int(k[1:]) for k in src if k.startswith("A") and int(k[1:]) >= 5):
        record = dict(source_row=i)
        record.update({src[c+"4"].lower().replace(" ", "_"): src.get(c+str(i), "") for c in "ABCDEFGHIJKLMN"})
        require(record["iso3"] in current, i)
        records.append(record)
        if record["record_type"] == "Supporting legal source" and record["primary_source"]:
            supporting[record["iso3"]].append(record)

    browser = {r["score_cell"]: r for r in read(ROOT / "source-index-2026.2.csv")}
    require(len(browser) == len(legal), "Source browser keys")
    checks = read(ROOT / CROSS)
    reference = {(r["iso3"], r["facet_code"]): r for r in checks}
    require(len(reference) == len(checks), "Repeated reference")
    output = []
    for r in legal:
        iso, facet, activity = key(r)
        sheet, n = r["source_sheet"], r["source_row"]
        value = book["Youth Scores"].get(r["score_cell"], "")
        require((value == "") == (r["score"] == "") and
                abs(float(value or 0)-float(r["score"] or 0)) < 0.00051, key(r))
        def cells(cols):
            return [book[sheet].get(c+n, "") for c in cols]
        if sheet == "Youth Sources":
            require(cells("ACE") == [iso, facet, "Current classification"], key(r))
            note, authority, scope, age, exceptions, rule, one, two = cells("FGHIJKLM")
        elif sheet == "Youth Digital Model":
            require(cells("B") == [iso] and facet == "DIGITAL", key(r))
            note, authority, exceptions, one, two = cells("ONRPQ")
            age = scope = rule = ""
        else:
            require(sheet == "Attendance and Care" and cells("AC") == [iso+"|"+facet, facet], key(r))
            day = activity == "Independent daytime movement"
            scope, authority, exceptions, one, two = cells("HIJKO" if day else "GIJKN")
            note = age = rule = ""
        # Recompute the browser join. Matching the full label recovers rows whose
        # facet field spells out the activity instead of using the short code.
        cells_used, urls, identical, other = [], [], [], []
        if sheet == "Youth Sources":
            for item in supporting[iso]:
                names = (item["facet_code"].casefold(), item["facet_or_right"].casefold())
                if facet != item["facet_code"] and activity.casefold() not in names:
                    continue
                j = str(item["source_row"])
                other.append(j)
                for link in re.split(r"\s+[;|]\s+", item["primary_source"]):
                    cells_used.append("L"+j)
                    urls.append(link)
                if note and note == item["finding_and_scope"]:
                    identical.append("L"+j)
        status = "direct" if r["source_urls"] else "related" if urls else "none"
        linked_fields = dict(link_status=status, supporting_cells=" | ".join(cells_used),
                             supporting_urls=" | ".join(urls), same_finding_cells=" | ".join(identical))
        expected = browser.pop(r["score_cell"])
        for field in ("iso3", "facet_code", "score", "source_sheet", "source_row"):
            require(expected[field] == r[field], (key(r), field))
        for field, text in linked_fields.items():
            require(expected[field] == text, (key(r), field))
        state = {"direct": "principal URL", "related": "related record only", "none": "no URL located"}[status]
        ref = reference.pop((iso, facet), None)
        if ref:
            require(facet in ("LIGHT", "HAZARD") and age == ref["index_age"] and ref["country"] == current[iso]["country"]
                    and ref["workbook_row"] == n and age.isdigit() and ref["ilab_age"].isdigit() and ref["report_year"] == "2025"
                    and ref["comparison"] == ("same" if age == ref["ilab_age"] else "different")
                    and ref["report_url"].startswith("https://www.dol.gov/agencies/ilab/resources/reports/child-labor/")
                    and ref["report_pdf"].startswith("https://www.dol.gov/sites/dolgov/files/ILAB/child_labor_reports/tda2025/"),
                    (iso, "Check age reference"))
        output.append(dict(iso3=iso, country=current[iso]["country"], facet_code=facet, activity=activity,
                           original_score=earlier[key(r)]["score"], score=r["score"], coverage=r["coverage"],
                           nominal_weight=r["nominal_weight"], score_cell=r["score_cell"], source_sheet=sheet,
                           source_row=n, url_status=state, source_urls=r["source_urls"],
                           finding=note, authority_or_status=authority, scope=scope, age=age,
                           conditions=exceptions, scoring_approach=rule, citation_1=one, citation_2=two,
                           related_rows=" | ".join(other), **linked_fields,
                           ilab_2025_age=ref["ilab_age"] if ref else "",
                           age_comparison=ref["comparison"] if ref else "", ilab_report=ref["report_url"] if ref else ""))
    require(not reference, "Unmatched references")
    scored = [r for r in output if r["score"]]
    n = len(scored)
    linked = sum(bool(r["source_urls"]) for r in scored)
    related = sum(r["url_status"] == "related record only" for r in scored)
    same = sum(r["link_status"] == "related" and bool(r["same_finding_cells"]) for r in scored)
    require(not browser and same == 182, "Check matching findings")
    print("Rows, scored, principal, related only, remaining:", len(output), n, linked, related, n-linked-related)
    print("Records, age checks, same, different, checks without principal URL:", len(records), len(checks),
          sum(x["comparison"] == "same" for x in checks), sum(x["comparison"] != "same" for x in checks),
          sum(bool(x["ilab_report"]) and not x["source_urls"] for x in scored))
    summary = (f'Of {n:,} scored activity rows, {linked:,} have a URL in the legal table. '
               f'Another {related:,} have only a related link in the workbook.')
    info = f"""Youth Rights Index 2026.2   |   https://mycroftroark.github.io/youth-rights-index/#evidence

Start with evidence.csv. Filter by ISO3, then activity. Score cells refer to Youth Scores.
The principal worksheet and row identify the finding, input or research note. Blank means
unscored. Zero is a score. Column names describe the fields across three different sheets.
The saved source text can contain earlier estimates. Use the score column for the revised grade.

{summary}
Related rows refer to the source_row column of records.csv, which reproduces Youth Sources.
The source browser and this file match the jurisdiction plus either the facet code or the
full activity name in supporting records. The supporting_cells and supporting_urls lists are
parallel. A repeated address means one cell contains several URLs. The same_finding_cells
field lists exact repeats of the principal finding, including {same} scored rows with related
links alone. Related records can describe earlier decisions or exceptions. A link does
not establish that an authority supports the grade. A blank URL can still have a named law.
The first web review of 29 December 2026 is documented in revision.csv.
The subsequent 66 records of the same day appear in provisions.csv. Join by score_cell.
The previous scores in each file refer to the immediately preceding web tables.
The URL status excludes the separate US Department of Labor comparison in work-ages.csv.
That comparison covers numeric thresholds only. Its sources, selection and limitations are at
https://mycroftroark.github.io/youth-rights-index/work-ages.html

Join source-checks.csv to evidence.csv by score_cell for supplementary references.
There can be several per activity. All 1,161 scored entries without either workbook
link have a separate source, scope note or comparison. Historical matches and age
differences do not establish how a jurisdiction should score today.
See SOURCE_CHECKS.md for definitions and source credits. To reproduce the comparisons
from these files, extract the entire archive and run python source_checks.py.

coverage.csv compares the original Zenodo tables (10.5281/zenodo.25167772) and the revised
web tables. Count distinct scored facet codes in each jurisdiction. Home and daytime
supervision share one code. For each of the 25 activity rows multiply nominal_weight by
coverage, sum within each jurisdiction and average across all 184 jurisdictions.
Original   {'   '.join(label(before))}
Revised    {'   '.join(label(after))}

To reproduce, run python check_evidence.py from the youth-rights-index repository.
The check reads local files. It cannot verify the interpretation or currency of a law.
Original material © Global Liberty Index, CC BY 4.0. Third-party sources retain their terms.
"""
    files = {"README.txt": info.encode(), "evidence.csv": table(output), "records.csv": table(records),
             "coverage.csv": table(changes), CROSS: (ROOT / CROSS).read_bytes().replace(b"\r\n", b"\n")}
    files.update(source_checks.validate(source_checks.load(files["evidence.csv"]),
                                        source_checks.load(files["records.csv"])))
    return files, label(after), summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Regenerate the evidence ZIP")
    args = parser.parse_args()
    files, (slots, mean), summary = collect()
    if args.build:
        with zipfile.ZipFile(PACKAGE, "w") as z:
            for name, value in files.items():
                z.writestr(zipfile.ZipInfo(name), value, zipfile.ZIP_DEFLATED, compresslevel=9)
        return
    with zipfile.ZipFile(PACKAGE) as z:
        require(z.namelist() == list(files), "Archive contents")
        for name, value in files.items():
            require(z.read(name) == value, name+" needs rebuilding")
    for name in ["index.html", "METHODOLOGY.md", "README.md"]:
        text = (ROOT / name).read_text(encoding="utf8")
        require(slots in text and mean in text, "Check reported coverage in "+name)
        if name == "index.html":
            require(summary in text, "Check source counts")
    page = (ROOT / "sources.html").read_text(encoding="utf8")
    archive = list(csv.DictReader(io.StringIO(files["evidence.csv"].decode("utf-8-sig"))))
    for status in ("direct", "related", "none"):
        total = sum(row["link_status"] == status and bool(row["score"]) for row in archive)
        require(f'?status={status}">{total:,} ' in page, "Check source browser counter for "+status)
    required = {"source-index-2026.2.csv", "sources.html", PACKAGE.name, CROSS, "work-ages.html", "check_evidence.py", "index.html", "README.md", "METHODOLOGY.md"}
    required.update(source_checks.ARCHIVE)
    required.update({"sources.js","DATA_DICTIONARY.md","RIGHTS.md"})
    script = (ROOT / "sources.js").read_text(encoding="utf8")
    data = source_checks.load(files["source-checks.csv"])
    pin = hashlib.sha256(files["source-checks.csv"]).hexdigest()
    require(f"table('source-checks.csv','{pin}')" in script, "Browser comparison checksum")
    decisions = source_checks.load(files['provisions.csv'])
    pin = hashlib.sha256(files['provisions.csv']).hexdigest()
    require(f"table('provisions.csv','{pin}')" in script, "Provision table checksum")
    for status, count in [('provisions',len(decisions)),
                          ('adjusted',sum(x['previous_score']!=x['revised_score'] for x in decisions))]:
        require(f'?status={status}">{count:,} ' in page and f'value="{status}"' in page,
                "Check provision filter for "+status)
    amounts = {
        "revised": lambda x: x["result"] == "revised",
        "checked": lambda x: True,
        "different": lambda x: x["result"].startswith("different "),
        "review": lambda x: x["result"] == "review",
        "schoolday": lambda x: x["source"] == "world" and x["facet_code"] == "HOURS",
    }
    for status, selected in amounts.items():
        total = len({x["score_cell"] for x in data if selected(x)})
        require(f'?status={status}">{total:,} ' in page and f'value="{status}"' in page,
                "Check comparison filter for "+status)
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf8").splitlines():
        digest, path = line.split("  ", 1)
        if path in required:
            required.remove(path)
            data = (ROOT / path).read_bytes()
            if not path.endswith(".zip"):
                data = data.replace(b"\r\n", b"\n")
            require(hashlib.sha256(data).hexdigest() == digest, path+" hash")
    require(not required, ("Missing checksums", sorted(required)))
    print("Evidence download and coverage checks passed.")


if __name__ == "__main__":
    main()
