"""Economic freedom and youth rights, edition 2026.2. Python 3.10+.
Run with Python to print both comparisons and write freedom-and-youth.csv.
Use --dec29 to compare the same economic inputs with the 29 December youth revision.
Sources: https://doi.org/10.5281/zenodo.25167710 and https://doi.org/10.5281/zenodo.25167772
"""
import argparse
import csv
import hashlib
import io
import statistics
import urllib.request
import urllib.parse
from pathlib import Path

ROOT = "https://mycroftroark.github.io/"
GLI = "youth-rights-index/study-inputs/data/GLI_Global_Liberty_2026.csv"
YRI = "youth-rights-index/study-inputs/data/GLI_Youth_Rights_2026.csv"
ECON = ["iso3", "country", "economic_rank", "economic_score", "economic_weight_covered"]
YOUTH = ["youth_rank", "youth_score", "weighted_legal_coverage", "core_inputs_scored"]


def load(path, expected):
    with urllib.request.urlopen(urllib.parse.urljoin(ROOT, path), timeout=30) as response:
        raw = response.read().replace(b"\r\n", b"\n")
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f"{path} differs from the 2026.2 source")
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    by_code = {row["iso3"]: row for row in rows}
    if len(by_code) != len(rows) or "" in by_code:
        raise ValueError("Each jurisdiction must occur exactly once")
    return by_code


def joined(dec29=False):
    g = load(GLI, "52aad71cb313ee2b435cd366ea0d15eaf36149a0f1d8e94f61db623223d94b56")
    if dec29:
        # The economic inputs are unchanged across both snapshots.
        y = load("https://raw.githubusercontent.com/MycroftRoark/youth-rights-index/"
                 "e97ad0cd7465d21a125e6037b6d7ca50edb7cf8e/GLI_Youth_Rights_2026.csv",
                 "39e5b132a4f1dfce6e2aeebaa71072204db6a7e96286aedfb3cc4afc4c29715d")
    else:
        y = load(YRI, "e1fb65583b31e58b4720c6138a6658cd1e82dd259658b8dbe95b7d28ee9fc806")
    if g.keys() != y.keys() or len(g) != 184:
        raise ValueError("Expected 184 matched identifiers")
    records = []
    for code in sorted(g):
        if not dec29 and g[code]["youth_rights_score"] != y[code]["youth_score"]:
            raise ValueError(f"Inconsistent youth score for {code}")
        records.append({**{k: g[code][k] for k in ECON}, **{k: y[code][k] for k in YOUTH}})
    return records


def complete(row):
    return (float(row["economic_weight_covered"]) == 1
            and float(row["weighted_legal_coverage"]) == 1
            and int(row["core_inputs_scored"]) == 8)


def midranks(values):
    # Re-rank each sample separately. Ties receive their mean rank.
    order = sorted(values)
    ranks = {v: order.index(v) + (order.count(v) + 1) / 2 for v in set(values)}
    return [ranks[v] for v in values]


def summarize(rows):
    x = [float(row["economic_score"]) for row in rows]
    y = [float(row["youth_score"]) for row in rows]
    rho = statistics.correlation(midranks(x), midranks(y))
    r = statistics.correlation(x, y)
    print(f"n = {len(rows):3d}   Spearman = {rho:.4f}   Pearson = {r:.4f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dec29", action="store_true", help="Use the 29 December 2026 youth scores")
    revised = parser.parse_args().dec29
    rows = joined(revised)
    name = "freedom-and-youth-dec29.csv" if revised else "freedom-and-youth.csv"
    summarize(rows)
    summarize([r for r in rows if complete(r)])
    with Path(name).open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, ECON + YOUTH, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
