"""Verify and rebuild the 2026.2 source index. Run with Python 3 and openpyxl."""
import csv
import io
import re
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import mean
from urllib.parse import urlsplit

from openpyxl import load_workbook
from openpyxl.utils.cell import coordinate_to_tuple

ROOT = Path(__file__).resolve().parent
PINNED = {
    'GLI_Youth_Legal_2026.csv': '5a6e927dc02ceb6a8cfd9a671158d85bddff236b0514a0c43062576bc5d1b248',
    'GLI_Youth_Rights_2026.csv': 'f5f96f1b37ee7b6cbe5b0bef1eec8ab59a8e5b3dfd4ae9d6cd7ac857a96520d3',
    'GLI_Youth_Rights_Index_2026.xlsx': '6cea2a5db62b96a63374346f75485e86a17f8fea9011a2d4312308c7d214e247',
}
FIELDS = ('iso3', 'facet_code', 'score_cell', 'score', 'source_sheet', 'source_row',
          'note_cell', 'link_status', 'supporting_cells', 'supporting_urls', 'same_finding_cells')


def check(ok, why):
    if not ok:
        raise ValueError(why)


def read(name):
    with (ROOT / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def main():
    for name, digest in PINNED.items():
        check(sha256((ROOT / name).read_bytes()).hexdigest() == digest, 'Changed input: ' + name)
    legal = read('GLI_Youth_Legal_2026.csv')
    ranks = read('GLI_Youth_Rights_2026.csv')
    book = load_workbook(ROOT / 'GLI_Youth_Rights_Index_2026.xlsx', read_only=True, data_only=True)
    sheets = {name: dict(enumerate(book[name].values, 1)) for name in
              ('Youth Scores', 'Youth Sources', 'Youth Digital Model', 'Attendance and Care')}
    book.close()
    records = defaultdict(list)
    for n, row in sheets['Youth Sources'].items():
        if row[4] == 'Supporting legal source' and row[11]:
            records[row[0]].append((n, row))

    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=FIELDS, lineterminator='\n')
    writer.writeheader()
    counts, seen, used, facets = Counter(), set(), set(), defaultdict(set)
    for a in legal:
        iso, code, cell = a['iso3'], a['facet_code'], a['score_cell']
        key = iso, code, a['activity']
        check(key not in seen, key)
        seen.add(key)
        rn, col = coordinate_to_tuple(cell)
        scores = sheets['Youth Scores'][rn]
        val = scores[col - 1]
        check(scores[1] == iso, cell)
        scored = a['score'] != ''
        check(abs(float(a['score']) - val) < 1e-8 if scored else val in (None, ''), cell)
        if scored:
            facets[iso].add(code)

        name, n = a['source_sheet'], int(a['source_row'])
        row = sheets[name][n]
        links, cells, same = [], [], []
        if name == 'Youth Sources':
            check((row[0], row[2], row[4]) == (iso, code, 'Current classification'), key)
            note = 'F'
            for j, ref in records[iso]:
                # Accept only an exact code or a whole activity label, ignoring letter case.
                if ref[2] != code and a['activity'].casefold() not in (
                        str(ref[2]).casefold(), str(ref[3]).casefold()):
                    continue
                check(j not in used, j)
                used.add(j)
                address = 'L' + str(j)
                for url in re.split(r'\s+[;|]\s+', ref[11]):
                    parts = urlsplit(url)
                    check(parts.scheme == 'https' and parts.hostname and not parts.username
                          and not re.search(r'[\s|<>"]', url), address)
                    cells.append(address)
                    links.append(url)
                if row[5] and row[5] == ref[5]:
                    same.append(address)
        elif name == 'Youth Digital Model':
            check(code == 'DIGITAL' and row[1] == iso, key)
            note = 'O'
        else:
            check(name == 'Attendance and Care' and row[0] == iso + '|' + code, key)
            note = 'O' if cell.startswith('AC') else 'N'
            if row[ord(note) - 65] is None:
                note = 'J'
        note_cell = note + str(n) if row[ord(note) - 65] is not None else ''
        check(note_cell or not scored, key)
        status = 'direct' if a['source_urls'] else 'related' if links else 'none'
        counts[scored, status] += 1
        counts['same'] += int(bool(same) and scored and status == 'related')
        writer.writerow(dict({k: a[k] for k in FIELDS[:6]}, note_cell=note_cell, link_status=status,
                             supporting_cells=' | '.join(cells), supporting_urls=' | '.join(links),
                             same_finding_cells=' | '.join(same)))

    check(len(seen) == 4600 and len(ranks) == len(facets) == 184, 'Unexpected coverage')
    check(all(len(facets[r['iso3']]) == int(r['legal_facets_scored']) for r in ranks), 'Facet counts')
    check(sum(map(len, facets.values())) == 4201, 'Scored facets')
    check(round(100 * mean(float(r['weighted_legal_coverage']) for r in ranks), 2) == 94.70, 'Coverage')
    check([counts[True, k] for k in ('direct', 'related', 'none')] == [2704, 470, 1206], counts)
    check(counts['same'] == 187, counts)
    path = ROOT / 'source-index-2026.2.csv'
    data = out.getvalue().encode('utf-8')
    path.write_bytes(data)
    print(counts, len(used), 'supporting rows')
    print(sha256(data).hexdigest(), path.name, len(data), 'bytes')


if __name__ == '__main__':
    main()
