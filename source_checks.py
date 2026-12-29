"""Build the supplementary comparisons. Python 3.10+, standard library only.

This script verifies table joins, comparison rules and counts.
It cannot establish the legal effect of the cited provisions.
See SOURCE_CHECKS.md for collection details and ways to repeat the source review.
"""
import argparse
import csv
import hashlib
import io
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "source-checks.csv"
LABOR = ("LIGHT", "APPRENTICE", "HAZARD", "WORKPERMIT")
ILO = "https://webapps.ilo.org/clodashboard/country/1A/"
WORLD = "https://www.worldpolicycenter.org/policies/"
FRA = "https://fra.europa.eu/en/"
AGE = "https://www.agemattersnow.org/"
OHADA = "https://www.ohada.org/"
DETAILS = "https://mycroftroark.github.io/youth-rights-index/sources.html"
ARCHIVE = ('ilo-ages.csv', 'source-checks.csv', 'legal-notes.csv', 'additional-sources.csv',
           'SOURCE_CHECKS.md', 'source_checks.py', 'revision.csv', 'provisions.csv')


def check(ok, why):
    if not ok:
        raise ValueError(why)


def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load(data):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'))))


def normalized(name):
    return (ROOT / name).read_bytes().replace(b"\r\n", b"\n")


def unique(rows, field):
    index = {r[field]: r for r in rows}
    check(len(rows) == len(index), 'Repeated ' + field)
    return index


def comparison(x, age):
    """Do not coerce a range or non-numeric response into a birthday."""
    raw, reading = x['age'], age.removesuffix(' years')
    if not raw and x['finding'].isdigit():
        raw = x['finding']  # Algeria records 19 in the finding column
    if not x['score']:
        return "unscored"
    if not raw.isdigit() or raw == "0" or not reading.isdigit():
        return "context"
    same = raw == reading
    proxy = "OR OLDER" in x['finding'] and x['finding'].startswith("2016 ")
    return ('same' if same else 'different') + (' proxy' if proxy else ' age')


def iri(url):
    u = urlsplit(url)
    return u.scheme == 'https' and u.hostname and not u.username and not u.password and not re.search(r'[\s|<>"]', url)


def assemble(evidence, records):
    by_cell = unique(evidence, "score_cell")
    by_row = unique(records, "source_row")
    provisions = unique(read('provisions.csv'), 'score_cell')
    check(len(provisions)==66 and Counter(p['decision'] for p in provisions.values()) ==
          {'Age':5,'Comparator':13,'Scope':1,'Citation':39,'Reference repair':8}, 'Review inventory')
    for cell, p in provisions.items():
        x = by_cell[cell]
        check(all(p[k] == x[k] for k in ('iso3','country','facet_code','source_row'))
              and x['score'] == p['revised_score'] and x['link_status'] == 'direct', ('Review join', cell))
        check(x['source_urls'] == ' | '.join(filter(None,[p['url'],p['second_url']]))
              and iri(p['url']) and all(iri(p[k]) for k in ('second_url','additional_check') if p[k]),
              ('Review links',cell))
        if cell != 'X173':
            check(all(p[i] == x[j] for i,j in [('finding','finding'), ('scope','scope'), ('age','age'),
                  ('authority','authority_or_status'), ('qualifications','conditions'), ('application','scoring_approach')]),
                  ('Review text', cell))
        changed = p['previous_score'] != p['revised_score']
        check(changed == (p['decision'] in ('Age','Scope','Comparator')) == bool(p['reason'])
              and (not changed or p['previous_basis']), ('Decision rationale',cell))
        if p['decision']=='Age':
            check(float(p['revised_score'])==round(10*(18-int(p['age']))/18,3),('Age formula',cell))
    ilo = unique(read('ilo-ages.csv'), 'iso3')
    ilab = unique(read('work-ages.csv'), 'workbook_row')
    notes = read('legal-notes.csv')
    check(len(by_cell) == 4600 and len(ilo) == 177 and len(ilab) == 167, 'Input sizes')
    check(hashlib.sha256(normalized('ilo-ages.csv')).hexdigest() ==
          "433798cd71f8d2f2100e0a68e9abb7d66456d388d62641044f317ec72108bc4b", "Recheck ILO vintage")
    notes_by_cell = defaultdict(list)
    for row in notes:
        x = by_cell[row['score_cell']]
        check((x['iso3'], x['facet_code'], x['score']) == (row['iso3'], row['facet_code'], row['grade']),
              ('Review note', row['score_cell']))
        notes_by_cell[x['score_cell']].append(row)

    previous = unique(read('additional-sources.csv'), 'score_cell')
    for cell, row in previous.items():
        x = by_cell[cell]
        check((x['iso3'], x['facet_code'], x['score'], 'F'+x['source_row']) ==
              (row['iso3'], row['facet_code'], row['published_grade'], row['note_cell']), cell)

    table = []
    consumed, seen = set(), set()
    for x in evidence:
        iso, facet, score_cell, finding = (x[k] for k in ('iso3', 'facet_code', 'score_cell', 'finding'))
        def add(kind, label, relation, value, detail, url, more=''):
            key = score_cell, kind, url
            check(key not in seen, ("Repeated comparison", key))
            seen.add(key)
            check(label and detail and iri(url) and (not more or iri(more)), key)
            check(relation in {'same age', 'same proxy', 'different age', 'different proxy',
                               'context', 'unscored', 'same category', 'related', 'review', 'revised', 'statute'}, key)
            recorded = ''
            if kind in ('ilo','ilab'):
                recorded = x['age'] or (finding if finding.isdigit() else '')
            elif kind == 'world':
                recorded = finding
            elif relation == 'same age':
                recorded = value
            check(not relation.startswith('different') or recorded and recorded != value, key)
            row = dict(iso3=iso, facet_code=facet, score_cell=score_cell, source_row=x['source_row'],
                       source=kind, label=label, result=relation, recorded=recorded, reported=value, scope=detail,
                       url=url, second_url=more)
            check(not any(s.lstrip().startswith(('=', '+', '-', '@')) for s in row.values()), key)
            table.append(row)

        if iso in ilo and facet in LABOR:
            # Keep negative / inapplicable codes in the raw download only.
            value = ilo[iso][facet]
            consumed.add((iso, facet))
            if value not in {"No", "N/A"}:
                check(re.fullmatch(r'\d\d(?: ?- ?\d\d| years)?', value), (iso, facet, value))
                label, scope, section = ILO_TYPES[facet]
                if (iso, facet) in ILO_FLAGS:
                    scope = ILO_FLAGS[iso, facet] + " " + scope
                result = comparison(x, value)
                if result.endswith("proxy"):
                    scope += " The index uses the lower end of an open age band."
                add("ilo", label, result, value, scope, ILO+iso, "https://webapps.ilo.org/clodashboard/section/"+section)
        if x['ilab_report']:
            other = ilab.pop(x['source_row'])
            result = comparison(x, other['ilab_age'])
            check(other['iso3'] == iso and other['facet_code'] == facet and other['index_age'] == x['age']
                  and other['comparison'] == result.split()[0], score_cell)
            add('ilab', 'US Labor Department · 2025', result, other['ilab_age'],
                'Compare the minimum age for '+('light work' if facet == 'LIGHT' else 'hazardous work')+
                ' in the laws table. Exceptions, geographic scope and dates can differ.',
                other['report_url'], other['report_pdf'])

        if score_cell in previous:
            r = previous[score_cell]
            add('note',r['authority_1'], 'revised' if iso=='HUN' else 'statute', '',
                r['finding']+' '+r['scope'], r['link_1'], r['link_2'])
            if r['link_3']:
                add('note', r['authority_3'], 'context', '', r['scope'], r['link_3'])
        for row in notes_by_cell[score_cell]:
            add(row['source'],row['label'],row['result'],'',row['scope'],row['url'],row['second_url'])

        # Earlier survey labels still identify dated comparisons after a legal
        # citation replaces the label in the workbook. Grade comparisons above
        # always use the updated age, never the earlier category.
        prior = provisions.get(score_cell)
        if prior and prior['previous_link']=='none':
            finding = prior['previous_label']
        elif not x['score'] or x['link_status'] != 'none':
            continue
        if (iso, facet) in LEGACY:
            n, alias = LEGACY[iso, facet]
            r = by_row[str(n)]
            check(r['iso3'] == iso and r['record_type']=='Supporting legal source' and r['facet_code']==alias,
                  ('Legacy row', n))
            add('legacy', 'Youth Sources L'+str(n), 'related','',
                'Earlier field “'+alias+'”. '+('The finding text matches exactly.' if finding == r['finding_and_scope']
                else 'Read the earlier entry alongside the current classification. Scope or wording differs.'),
                r['primary_source'])
        spec = world(dict(x, finding=finding))
        if spec:
            label, detail, slug = spec
            if prior:
                detail = 'Earlier workbook category. ' + detail.replace('The category agrees','The earlier category agreed')
            add('world', label, 'context' if prior else 'same category','', detail, WORLD+slug)
        if 'UNICEF' in finding and facet in AGE_FIELDS:
            field, label, scope = AGE_FIELDS[facet]
            n = re.search(r'\b(1[0-9])\b', finding)
            check(n and iso in AGES and n[1] == AGES[iso][field].rstrip("'"), (iso, facet, finding))
            value = AGES[iso][field]
            if value.endswith("'"):
                scope += " The original table marks exceptions."
            if iso in {"ALB", "RUS", "TUR"}:
                scope += " The publisher flagged these national data for verification."
            if iso in {"BGR", "HRV", "ROU"}:
                scope += " The researchers mark these FRA data provisional."
            add('age-matters', label, 'same age', value.rstrip("'"), scope, AGE, AGE+"methodology/#notation")
        if facet == "BUSINESS" and finding == "OHADA ART.7: MINOR TRADE BAR; EMANCIPATION EXCEPTION":
            check(iso in OHADA_MEMBERS, ("OHADA membership", iso))
            add('ohada', 'OHADA · Article 7', 'statute', '',
                'The Uniform Act on General Commercial Law bars trading by an unemancipated minor. It leaves national emancipation conditions and distinct company roles to be checked.',
                OHADA+'wp-content/uploads/2016/05/4.pdf#page=6', OHADA+'presentation-generale/')
        if facet == 'PASSPORT' and finding.startswith('18; PASSPORT NO PARENTAL CONSENT (2017)'):
            check(iso in PASSPORT, ("FRA passport", iso))
            add('fra','FRA · Passport application', 'context','',
                'The 2017 survey covers consent to obtain a passport. Check separately whether an unaccompanied departure requires consent.',
                FRA+FRA_PASS)
        if facet == 'PASSPORT' and finding.startswith('ABROAD 18 WITHOUT GUARDIAN'):
            check(iso in TRAVEL, ("FRA travel", iso))
            add('fra','FRA · Independent travel', 'same age','18',
                'The 2017 report identifies this country in its discussion of leaving without parental consent. Eligibility to apply for a passport is a separate question.',
                FRA+FRA_PASS)
        if facet == 'MEDICAL' and (iso in FRA_CAPACITY or iso=='LVA'):
            if iso=='LVA':
                check(finding=='14', score_cell)
                add('fra','FRA · Medical consent', 'same age','14',
                    'The 2017 survey reports a general treatment threshold. Refusal and particular procedures may differ.', FRA+FRA_MED)
            else:
                check(finding.startswith('CAPACITY TEST'), score_cell)
                add('fra','FRA · Medical consent','same category','',
                    'This 2017 comparison describes individual maturity assessment. It does not measure the privacy of records or justify a particular numerical grade.', FRA+FRA_MED)
        if facet == 'LITIGATE' and finding.startswith('18 (special-case standing earlier)'):
            check(iso in FRA_EU, ("FRA litigation", iso))
            add('fra','FRA · Civil proceedings','context','',
                'The EU study separates general plaintiff capacity from specific exceptions. '+
                FRA_COURT.get(iso, 'The general comparison alone cannot establish the details of a national exception.'),
                FRA+'content/age-which-child-plaintiff-can-bring-civil-case-court-their-own')
    check(not ilab and len(consumed) == 708, "Unmatched labor records")
    changes = unique(read("revision.csv"), "score_cell")
    check(set(changes)=={x["score_cell"] for x in table if x["result"]=="revised"}
          == {"I73","P165","C150","H150"}, "Revision notes")
    for k, item in changes.items():
        x = by_cell[k]
        check(item["iso3"]==x["iso3"] and item["facet_code"]==x["facet_code"]
              and item["source_row"]==x["source_row"] and item["revised_score"]==x["score"]
              and item["url"]+" | "+item["second_url"]==x["source_urls"],("Revision row",k))
    return table


ILO_TYPES = {
    'LIGHT': ('ILO · Light work', 'Check whether a general floor, holiday work or a narrower permission is reported.', '2B'),
    'APPRENTICE': ('ILO · Apprenticeship', 'Compare training routes and employer contracts separately.', '2E'),
    'HAZARD': ('ILO · Hazardous work', 'Check the covered occupations and any exceptions for training.', '2F'),
    'WORKPERMIT': ('ILO · Entry into work', 'The employment threshold may differ from a limited route with permission.', '2A'),
}
ILO_FLAGS = {
    ('ALB','APPRENTICE'): 'The profile cites a proposed amendment. The age alone is unsafe to use as enacted law.',
    **{(iso,facet): 'The profile gives no provision in the law field.' for iso,facet in
       [('BLZ','LIGHT'),('DOM','LIGHT'),('GNQ','APPRENTICE'),('KGZ','APPRENTICE'),('NAM','APPRENTICE')]},
    **{(iso,facet): 'The profile names a bill. Check enactment and commencement.' for iso,facet in
       [('SWZ','HAZARD'),('SWZ','WORKPERMIT'),('ZAF','HAZARD')]},
}

# These sixteen additional rows have individually checked aliases. Never match
# arbitrary column letters, substrings, or other jurisdictions automatically.
LEGACY = {}
for alias, facet, pairs in [
    ('MED_PRIVACY', 'CONFIDENTIAL', 'CHE4625 BRA4626'),
    ('EMPLOYMENT', 'SERVICE', 'XKX4756 GUY4909 GIN4923 BWA4984 ZWE4990'),
    ('CIVIL STANDING','LITIGATE','SLB5062 ZMB5063 SGP5064 BTN5067 NAM5068'),
    ('GUARDIANSHIP REVIEW','GUARDIAN','BWA5069'),
    ('Youth-only working-hour controls','HOURS','YEM5091 FIN5207 JPN5220')]:
    for pair in pairs.split():
        LEGACY[pair[:3],facet] = int(pair[3:]), alias


def world(x):
    """Select only full label matches reviewed on the public maps."""
    f, code = x['finding'],x['facet_code']
    if code=='SCHOOL' and x['iso3']!='AFG' and f in {
            '2026 COMPULSORY COVERAGE: THROUGH START OF SECONDARY',
            '2026 COMPULSORY COVERAGE: THROUGH COMPLETION OF SECONDARY',
            '2026 COMPULSORY COVERAGE: PRIMARY ONLY'}:
        return ('WORLD · Schooling, 2026',
                'The February 2026 map covers formal education guarantees, including policy. It does not by itself establish enforcement or an individual right to leave school.',
                'do-national-policies-laws-or-constitutions-make-education-compulsory')
    if code=='HOURS' and f in {'8+ hours','6–7.9 hours','3–5.9 hours','Only light work at 16'}:
        return ('WORLD · School day, 2016',
                'The category agrees for a school day at 16. The index asks for an ordinary working day for older youth. Check national law before using this category for that purpose.',
                'how-many-hours-are-16-year-olds-legally-protected-from-working-on-a-school-day')
    if code=='WORKPERMIT' and re.fullmatch(r'2016 EMPLOYMENT ENTRY \(PARENT-EXC\): (14|15|16 OR OLDER|NO NATIONAL MINIMUM)',f):
        return ('WORLD · Work entry, 2016',
                'The October 2016 map includes the parental permission exception. A band does not identify an exact threshold or establish later law.',
                'what-is-the-minimum-age-for-admission-to-employment')
    if code=='LIGHT' and re.fullmatch(r'2016 LIGHT-WORK MIN: (12|13|14|15 OR OLDER|NO NATIONAL MINIMUM)',f):
        return ('WORLD · Light work, 2016',
                'The October 2016 comparison uses its own definition of light work. An open age band is a proxy.',
                'what-is-the-minimum-age-for-light-work')


AGE_FIELDS = {
    'LITIGATE':(0,'Age Matters · Court access', 'The historical comparison measures access to a remedy. Initiating and controlling an ordinary civil suit can require different powers.'),
    'SCHOOL':(1,'Age Matters · School leaving','The table reports the end of mandatory schooling. Later reforms can change the leaving age.'),
    'MEDICAL':(2,'Age Matters · Treatment', 'The table concerns treatment or surgery. Independent advice and control of medical records are separate questions.'),
}
# Historical cells used in the lookup, retaining flags for exceptions.
AGES = {
    'ALB':('16',"16'",''), 'ARM':("18'",'16',''), 'AZE':('14','17','18'),
    'BLR':('14','17',''), 'BIH':('','15',''), 'BGR':('','16',''), 'HRV':('','15',''),
    'GEO':('14','15',''), 'KAZ':('14','18',''), 'KGZ':('14','15',''), 'MKD':('16','16',''),
    'MDA':('14','18',''), 'MNE':('16','15',''), 'ROU':('','17',''), 'RUS':('14',"18'",''),
    'SRB':('10','',''), 'TJK':('14','16','18'), 'TUR':("18'",'',"18'"), 'TKM':('','18',"18'"),
    'UKR':('14','17',''), 'UZB':('14','',''),
}
OHADA_MEMBERS = 'BEN BFA CAF CIV CMR COD COG COM GAB GIN GNB GNQ MLI NER SEN TCD TGO'.split()
PASSPORT = 'AUT BEL BGR CYP CZE DEU DNK ESP FIN GRC HRV HUN IRL ITA MLT SVN SWE'.split()
TRAVEL = 'FRA LTU LUX LVA NLD POL PRT ROU SVK'.split()
FRA_EU = PASSPORT + TRAVEL + ['EST','GBR']
FRA_CAPACITY = 'AUT BEL CZE EST DEU LUX'.split()
FRA_PASS = 'publication/2017/mapping-minimum-age-requirements/applying-passport'
FRA_MED = 'publication/2017/mapping-minimum-age-requirements-concerning-rights-child-eu/consenting-medical-treatment-without-parental-consent'
FRA_COURT = {
    'AUT':'The report mentions custody claims from 14.',
    'BEL':'The report describes a case-specific court decision.',
    'CZE':'Examples at 16 concern marriage, business approval or legal capacity.',
    'DEU':'Authority to conduct a business or sign an employment contract can affect standing.',
    'EST':'The family-law example involves a maturity test from 14.',
    'FIN':'The report discusses employment, property and paternity from 15.',
    'HUN':'The examples at 14 include certain earnings or parentage matters.',
    'ITA':'The report identifies an employment exception at 15.',
    'LVA':'The report identifies property and employment exceptions at 15.',
    'LTU':'The exceptions depend on the claimant’s capacity in the underlying legal relationship.',
    'NLD':'The report distinguishes family matters at 12 from certain authorised contracts at 16.',
    'POL':'The report identifies certain personal family or guardianship matters from 13.',
    'SVK':'Courts can decide individual exceptions.',
    'SVN':'The report describes family and contract claims from 15.',
}


def encode(rows):
    out = io.StringIO(newline='')
    w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return out.getvalue().encode('utf-8')


def validate(evidence, records, build=False):
    rows = assemble(evidence, records)
    bycell = defaultdict(list)
    for item in rows:
        bycell[item['score_cell']].append(item)
    missing = {x['score_cell'] for x in evidence if x['score'] and x['link_status']=='none'}
    linked = missing & bycell.keys()
    work = {x['score_cell'] for x in evidence if x['score_cell'] in missing and x['facet_code'] in LABOR+('HOURS','SCHOOL')}
    different = {x['score_cell'] for x in rows if x['result'] in ('different age','different proxy')}
    counts = Counter(x['source'] for x in rows)
    print('Reference rows:', len(rows), 'distinct activities:',len(bycell), 'comparisons by type:',dict(counts))
    print('Additional references:',len(linked),'of',len(missing),
          'remaining:',len(missing-linked),'work and schooling:',len(linked&work),'of',len(work),
          'different age fields:',len(different))
    check(len(missing)==1161 and len(work)==885 and linked == missing, 'Review source coverage')
    check(counts == Counter(ilo=575, ilab=167, world=499, report=64, law=81, crin=34,
                            fra=80, ohada=17, legacy=16, note=8, **{'age-matters':38}), counts)
    proxy = {x['score_cell'] for x in rows if x['result']=='different proxy'}
    raw = {x['score_cell'] for x in rows if x['result']=='different age'}
    review = {x['score_cell'] for x in rows if x['result']=='review'}
    schools = {x['score_cell'] for x in rows if x['source']=='world' and x['facet_code']=='HOURS'}
    check((len(rows),len(bycell),len(different),len(raw),len(proxy),len(review),len(schools))
          == (1579,1258,51,47,4,5,151), 'Reconcile browser filters and counts')
    check(Counter(x['result'] for x in rows if x['source']=='ilo') ==
          Counter({'same age':506,'different age':18,'same proxy':36,'different proxy':4,
                   'context':8,'unscored':3}), 'ILO comparisons')
    check(sum(bool(x['score']) for x in evidence if x['score_cell'] in bycell)==1255, 'Scored comparisons')
    encoded = encode(rows)
    if build:
        OUT.write_bytes(encoded)
    else:
        check(normalized(OUT.name) == encoded, "Source comparisons differ")
    return {name: normalized(name) for name in ARCHIVE}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', action='store_true',help='Rebuild the sidecar CSV from the archived observations')
    build = parser.parse_args().build
    if (ROOT / 'evidence.csv').exists():
        validate(read('evidence.csv'),read('records.csv'),build)
    else:
        with ZipFile(ROOT / 'evidence.zip') as z:
            validate(load(z.read('evidence.csv')), load(z.read('records.csv')), build)
