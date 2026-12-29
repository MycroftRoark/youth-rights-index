'use strict'
const $ = id => document.getElementById(id)
const check = ok => { if (!ok) throw Error('Unexpected source data') }
const split = s => s ? s.split(' | ') : []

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
  const response = await fetch(path)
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
function render(a) {
  const tr = $('results').insertRow()
  const title = add(tr, 'th', a.country)
  title.scope = 'row'
  add(title, 'small', a.activity)
  const score = tr.insertCell()
  add(score, 'strong', a.score || 'Unscored', 'score')
  add(score, 'small', 'Youth Scores ' + a.score_cell)
  if (+a.coverage > 0 && +a.coverage < 1) add(score, 'small', (100*a.coverage).toFixed(1) + '% covered', 'warn')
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
  if (!a.source_urls) add(links, 'span', a.supporting_urls ? 'No direct URL' : update ? 'No workbook link' : 'No link found', 'warn')
  split(a.source_urls).forEach((url,j) => source(links, url, 'Direct ' + (j+1) + ' · '))
  const related = split(a.supporting_urls)
  if (related.length) {
    const cells = split(a.supporting_cells), same = split(a.same_finding_cells)
    const group = a.source_urls ? add(links, 'details', '', 'extra') : links
    if (a.source_urls) add(group, 'summary', 'Related links (' + related.length + ')')
    add(group, 'small', 'Related · Youth Sources')
    related.forEach((url,j) => source(group, url, cells[j] + ' · '))
    if (same.length) add(group, 'small', 'Same finding at ' + same.join(', '))
  }
}
function download(records) {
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
  const [crosswalk, legal, ranks] = await Promise.all([
    table('source-index-2026.2.csv','40ed11e14cb0da1d1080174e417f9c71cabc580b47fa906ebd4066a725582c84'),
    table('GLI_Youth_Legal_2026.csv','5a6e927dc02ceb6a8cfd9a671158d85bddff236b0514a0c43062576bc5d1b248'),
    table('GLI_Youth_Rights_2026.csv','f5f96f1b37ee7b6cbe5b0bef1eec8ab59a8e5b3dfd4ae9d6cd7ac857a96520d3')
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
    $('range').textContent = end ? (offset+1) + '–' + end : 'No matches'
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
      if (!a.score) return false
      if (status === 'same') return a.link_status === 'related' && !!a.same_finding_cells
      return a.link_status === status
    })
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
