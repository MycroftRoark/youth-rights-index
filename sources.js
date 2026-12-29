'use strict'
const $ = id => document.getElementById(id)
const check = ok => { if (!ok) throw Error('Unexpected source data') }
const split = s => s ? s.split(' | ') : []
const extra = new Map()
const newFilters = ['checked','different','review','revised','schoolday']
const different = x => x.result.startsWith('different')
const schoolDay = x => x.source === 'world' && x.facet_code === 'HOURS'
const signals = {
  'same age':'Same age', 'same proxy':'Same as band floor',
  'different age':'Ages differ', 'different proxy':'Differs from band floor',
  'context':'Context', 'same category':'Same category', 'statute':'Legal text',
  'related':'Earlier record', 'review':'Review needed', 'revised':'29 Dec · first review', 'unscored':'Unscored here'
}

// Use the same CSV rules as the country comparison page.
function parse(s) {
  let data = [], line = [], cell = '', quoted = false
  for (let j = 0; j < s.length; j++) {
    const c = s[j]
    if (c === '"') {
      if (quoted && s[j+1] === '"') { cell += '"'; j++ }
      else quoted = !quoted
    } else if (quoted) cell += c
    else if (c === ',') { line.push(cell); cell = '' }
    else if (c === '\n') { line.push(cell); data.push(line); line = []; cell = '' }
    else if (c !== '\r') cell += c
  }
  if (line.length || cell) data.push(line.concat(cell))
  const fields = data.shift()
  return data.map(row => {
    check(row.length === fields.length)
    return Object.fromEntries(fields.map((k,j) => [k,row[j]]))
  })
}

async function table(path, expected) {
  const response = await fetch(path, {cache:'no-cache'})
  check(response.ok)
  const bytes = await response.arrayBuffer()
  const hash = new Uint8Array(await crypto.subtle.digest('SHA-256', bytes))
  check(Array.from(hash, b => b.toString(16).padStart(2,'0')).join('') === expected)
  return parse(new TextDecoder().decode(bytes))
}

function add(parent, tag, value, style = '') {
  const el = document.createElement(tag)
  el.textContent = value
  el.className = style
  parent.append(el)
  return el
}
function source(parent, url, label) {
  const loc = new URL(url)
  check(loc.protocol === 'https:' && !loc.username && !loc.password)
  const link = add(parent, 'a', label + loc.hostname.replace(/^www\./,'') + ' ↗')
  link.href = url
  link.rel = 'noreferrer'
  link.title = url
}
function showCheck(parent, x) {
  const flag = x.result === 'review' || different(x)
  const group = add(parent, 'div', '', 'check' + (flag ? ' flagged' : ''))
  add(group, 'strong', x.label)
  let caption = signals[x.result]
  if (x.recorded) caption += (x.source === 'world' ? ' · ' : ' · Index ') + x.recorded
  if (x.reported) caption += ' · Source ' + x.reported
  add(group, 'small', caption, flag ? 'warn' : '')
  add(group, 'p', x.scope)
  if (x.result === 'revised') return  // Both URLs are already shown as direct links.
  source(group, x.url, '')
  if (x.second_url) source(group, x.second_url, x.source === 'ilo' ? 'Table · ' : x.source === 'ilab' ? 'PDF · ' : 'Also · ')
}
const order = x => x.result === 'revised' ? -1 : x.result === 'review' ? 0 : different(x) ? 1 : x.result === 'statute' ? 2 : 3
function prepareChecks(rows, byCell) {
  const pending = new Map()
  check(rows.length === 1579)
  for (const x of rows) {
    const record = byCell.get(x.score_cell)
    check(record && ['iso3','facet_code','source_row'].every(k => record[k] === x[k]))
    check(Object.hasOwn(signals,x.result) && x.scope && x.label && x.url)
    for (const href of [x.url,x.second_url].filter(Boolean)) {
      const loc = new URL(href)
      check(loc.protocol === 'https:' && !loc.username && !loc.password)
    }
    if (!pending.has(x.score_cell)) pending.set(x.score_cell, [])
    pending.get(x.score_cell).push(x)
  }
  check(pending.size === 1258 && [...byCell.values()].every(a =>
    !a.score || a.link_status !== 'none' || pending.has(a.score_cell)))
  for (const [key,items] of pending) extra.set(key,items.sort((a,b) => order(a)-order(b)))
}
const decisions = new Map()
const decisionFields = ['decision','previous_score','previous_basis','authority','support','scope','finding','age',
                        'qualifications','application','reason','additional_check']
const provisionFilters = ['provisions','adjusted']
const changed = item => item.previous_score !== item.revised_score
function prepareDecisions(rows, records) {
  const index = new Map(records.map(a => [a.score_cell,a]))
  check(rows.length === 66 && rows.filter(changed).length === 19)
  for (const row of rows) {
    const a = index.get(row.score_cell)
    check(a && !decisions.has(row.score_cell) && ['iso3','facet_code','source_row'].every(k=>a[k] === row[k]))
    check(row.revised_score === a.score && a.source_urls === [row.url,row.second_url].filter(Boolean).join(' | '))
    check(row.authority && row.finding && row.application && changed(row) === !!row.reason)
    if (row.additional_check) {
      const loc = new URL(row.additional_check)
      check(loc.protocol === 'https:' && !loc.username && !loc.password)
    }
    decisions.set(row.score_cell,row)
  }
}
function showDecision(parent, row) {
  const group = add(parent, 'div', '', 'check provision')
  add(group, 'strong', row.authority)
  add(group, 'small', row.support + ' · ' + row.scope)
  add(group, 'p', row.finding)
  const details = add(group, 'details', '', 'extra')
  add(details, 'summary', changed(row) ? 'Why the grade changed' : 'Scope and scoring')
  for (const text of [row.previous_basis,row.qualifications,row.reason,row.application]) {
    if (text) add(details, 'p', text)
  }
  if (row.additional_check) source(details,row.additional_check,'Also · ')
}
function render(a) {
  const tr = $('results').insertRow()
  const title = add(tr, 'th', a.country)
  title.scope = 'row'
  add(title, 'small', a.activity)
  const score = tr.insertCell()
  add(score, 'strong', a.score || 'Unscored', 'score')
  add(score, 'small', 'Youth Scores ' + a.score_cell)
  if (+a.coverage > 0 && +a.coverage < 1) add(score, 'small', (100*a.coverage).toFixed(1) + '% covered', 'warn')
  const decision = decisions.get(a.score_cell)
  if (decision && changed(decision)) add(score, 'small', 'Was ' + decision.previous_score + ' · ' + decision.decision)
  const note = tr.insertCell()
  add(note, 'span', a.source_sheet + ' ' + (a.note_cell || 'row ' + a.source_row))
  if (!a.note_cell) add(note, 'small', 'No finding in the note cell')
  add(note, 'a', 'Open record ↗').href = a.record_url
  const update = document.getElementById('note-' + a.score_cell)
  if (update) {
    const link = add(note, 'a', 'Additional legal check')
    link.href = '#' + update.id
    link.onclick = () => { $('supplement').open = true }
  }
  const links = tr.insertCell()
  const items = extra.get(a.score_cell) || []
  if (!a.source_urls) add(links, 'small', a.supporting_urls ? 'No direct URL' : 'No link in workbook lookup')
  split(a.source_urls).forEach((url,j) => source(links, url, 'Direct ' + (j+1) + ' · '))
  if (decision) showDecision(links, decision)
  const related = split(a.supporting_urls)
  if (related.length) {
    const cells = split(a.supporting_cells), same = split(a.same_finding_cells)
    const group = a.source_urls ? add(links, 'details', '', 'extra') : links
    if (a.source_urls) add(group, 'summary', 'Related links (' + related.length + ')')
    add(group, 'small', 'Related · Youth Sources')
    related.forEach((url,j) => source(group, url, cells[j] + ' · '))
    if (same.length) add(group, 'small', 'Same finding at ' + same.join(', '))
  }
  if (items.length) {
    showCheck(links,items[0])
    if (items.length > 1) {
      const rest = add(links, 'details', '', 'extra')
      add(rest, 'summary', 'More references (' + (items.length-1) + ')')
      items.slice(1).forEach(x => showCheck(rest,x))
    }
  }
}
function download(selected) {
  const fields = ['source','label','result','recorded','reported','scope','url','second_url']
  const records = !extra.size ? selected.map(a => ({...a})) : selected.map(a => {
    const items = extra.get(a.score_cell) || []
    const values = fields.map(k => ['check_' + k,items.map(x => x[k]).join(' | ')])
    return {...a,check_count:String(items.length), ...Object.fromEntries(values)}
  })
  const withReview = decisions.size && records.some(a => decisions.has(a.score_cell))
  if (withReview) for (const a of records) {
    const item = decisions.get(a.score_cell)
    for (const key of decisionFields) a['review_' + key] = item ? item[key] : ''
  }
  const keys = Object.keys(records[0])
  const quote = x => '"' + x.replaceAll('"','""') + '"'
  const lines = [keys.join(','), ...records.map(a => keys.map(k => quote(a[k])).join(','))]
  const file = new Blob(['\ufeff', lines.join('\r\n') + '\r\n'], {type:'text/csv;charset=utf-8'})
  const a = document.createElement('a')
  a.download = ['youth-sources-2026.2', ...filters.map(el => el.value)].filter(Boolean).join('-') + '.csv'
  a.href = URL.createObjectURL(file)
  a.click()
  setTimeout(() => URL.revokeObjectURL(a.href), 30000)
}

const filters = ['country','activity','status'].map($)
async function start() {
  $('loading').textContent = 'Opening source records…'
  const [crosswalk, legal, ranks, checks, reviews] = await Promise.all([
    table('source-index-2026.2.csv','7f2770a66b8647b90a9628dad4ffd93b2657de9b6037251610c1fd12b4f82955'),
    table('GLI_Youth_Legal_2026.csv','3e59b564f997accf47c861be59d700075d4c0763574fff06fecc74f30593c594'),
    table('GLI_Youth_Rights_2026.csv','f4721df0add84688275d32ad37c7f58f438592d6d770c0652863e54c5ec5ad70'),
    table('source-checks.csv','9eb99a052598f07fc58fb5c394e6fd1573aa0016e3d408fa66f078502c8a1e31').catch(() => []),
    table('provisions.csv','5440cb47eb8f1dd4ca65456f101ee71b3a1eb395592938bdbad8f24d4a114672').catch(() => [])
  ])
  const byCell = new Map(crosswalk.map(a => [a.score_cell,a]))
  const byISO = new Map(ranks.map(a => [a.iso3,a]))
  check(legal.length === 4600 && byCell.size === legal.length && byISO.size === 184)
  const keys = Object.keys(ranks[0])
  const columns = 'C D E F G H I J K L M N O P Q R S T U V W X AA AB AC'.split(' ')
  const records = legal.map(a => {
    const b = byCell.get(a.score_cell), r = byISO.get(a.iso3)
    check(['iso3','facet_code','score','source_sheet','source_row'].every(k => a[k] === b[k]))
    const i = columns.indexOf(a.score_cell.replace(/\d+$/, ''))
    const key = keys[keys.indexOf('light_work_score') + i]
    check(i >= 0 && (a.score === '') === (r[key] === '') && Math.abs(+r[key]-a.score) < .00051)
    const record_url = 'https://mycroftroark.github.io/global-liberty-index/youth.html#country/' + a.iso3 + '/youth/' + key
    return {country:r.country, ...a, ...b, record_url}
  })
  const activities = new Map(records.map(a => [a.facet_code,a.activity]))
  try { prepareDecisions(reviews,records) }
  catch {
    decisions.clear()
    $('provision-warning').hidden = false
    for (const item of $('status').options) if (provisionFilters.includes(item.value)) item.disabled = true
  }
  try { prepareChecks(checks,byCell) }
  catch {
    extra.clear()
    $('fallback').hidden = false
    for (const item of $('status').options) if (newFilters.includes(item.value)) item.disabled = true
  }
  activities.set('SUPERVISION','Home supervision and daytime movement')
  for (const [id, name] of activities) $('activity').add(new Option(name,id))
  for (const r of ranks.sort((a,b) => a.country.localeCompare(b.country,'en'))) {
    $('country').add(new Option(r.country + ' (' + r.iso3 + ')',r.iso3))
  }
  const query = new URLSearchParams(location.search)
  let matched, offset = 0
  const size = 25
  function display() {
    const end = Math.min(matched.length,offset+size)
    $('results').replaceChildren()
    matched.slice(offset,end).forEach(render)
    $('count').textContent = matched.length.toLocaleString('en') + (matched.length === 1 ? ' record' : ' records')
    $('range').textContent = end ? (offset+1) + '–' + end :
      (!extra.size && newFilters.includes($('status').value)) ||
      (!decisions.size && provisionFilters.includes($('status').value)) ? 'References unavailable' : 'No matches'
    $('prev').disabled = !offset
    $('next').disabled = end >= matched.length
    $('save').disabled = !matched.length
  }
  function select() {
    const [country, activity, status] = filters.map(el => el.value)
    const params = new URLSearchParams()
    for (const el of filters) if (el.value) params.set(el.id, el.value)
    history.replaceState(null, '', location.pathname + (params.size ? '?' + params : ''))
    matched = records.filter(a => {
      if (country && a.iso3 !== country || activity && a.facet_code !== activity) return false
      if (!status) return true
      if (status === 'unscored') return a.score === ''
      const checks = extra.get(a.score_cell) || []
      if (status === 'provisions') return decisions.has(a.score_cell)
      if (status === 'adjusted') return decisions.has(a.score_cell) && changed(decisions.get(a.score_cell))
      if (status === 'checked') return checks.length > 0
      if (status === 'different') return checks.some(different)
      if (status === 'revised') return checks.some(x => x.result === 'revised')
      if (status === 'review') return checks.some(x => x.result === 'review')
      if (status === 'schoolday') return checks.some(schoolDay)
      if (!a.score) return false
      if (status === 'same') return a.link_status === 'related' && !!a.same_finding_cells
      return a.link_status === status
    })
    $('hint').textContent = ({
      different:'Check the age fields, scope and dates. A band floor is the lower end of a category such as 16 or older.',
      provisions:'The second review covers 66 records in ten jurisdictions. Expand a record for the limits of the provision and the reason for the grade.',
      adjusted:'Five changes concern legal ages. The other fourteen concern the scope of a right or the treatment of equivalent conditions.',
      revised:'The two direct links on each row give the legal text and a second source. Open the record to see the underlying finding.',
      review:'The cited text may change how this score should be read. The score shown is the published value.',
      schoolday:'The historical map covers a school day at age 16. The index measures an ordinary working day for older teens.',
      none:'These scored rows have no link under either workbook test. The supplemental sources are shown separately.',
      checked:'Several references may concern one score cell. Three unscored observations in the full dataset have comparisons.'
    })[status] || ''
    const detail = Array.from(document.querySelectorAll('.review')).find(el =>
      el.dataset.country === country && el.dataset.facet === activity)
    const targeted = detail && matched.some(a => 'note-' + a.score_cell === detail.id)
    for (const el of document.querySelectorAll('.review')) el.hidden = !!targeted && el !== detail
    $('supplement').open = !!targeted
    $('supplement').querySelector('summary').textContent = targeted
      ? 'Additional legal check · ' + detail.querySelector('h3').textContent
      : 'Six additional legal checks, including Hungary’s age-16 exception'
    offset = 0
    display()
  }
  for (const el of filters) {
    const val = query.get(el.id)
    if (Array.from(el.options).some(o => o.value === val)) el.value = val
    el.onchange = select
  }
  function page(step) {
    offset += step * size
    display()
    $('count').scrollIntoView()
  }
  $('prev').onclick = () => page(-1)
  $('next').onclick = () => page(1)
  $('save').onclick = () => download(matched)
  const anchor = location.hash
  select()
  if (/^#note-[A-Z]+[0-9]+$/.test(anchor)) {
    const note = document.getElementById(anchor.slice(1))
    if (note && !note.hidden) {
      $('supplement').open = true
      note.scrollIntoView()
    }
  }
  $('reader').hidden = false
  $('loading').textContent = ''
}
start().catch(() => {
  $('loading').textContent = 'Could not verify all three 2026.2 tables. Reload or use the downloads above.'
})
