'use strict'
const $ = id => document.getElementById(id)
const by = new Map(rows.map(r => [r.iso3, r]))
const keys = Object.keys(rows[0]).filter(k => k.endsWith('_score'))
const names = {
  youth_score:'Overall', legal_score:'Legal autonomy', core_score:'Core',
  employment_service_contract_score:'Employment and service contracts',
  medical_consent_refusal_score:'Medical consent and refusal',
  borrowing_credit_score:'Borrowing and credit', passport_travel_score:'Passport and travel consent',
  bank_payments_score:'Bank accounts and payments', truancy_score:'Attendance enforcement',
  self_directed_schooling_score:'Self-directed schooling', curfew_freedom_score:'Freedom from curfews'
}
const label = k => names[k] || k[0].toUpperCase()+k.slice(1,-6).replaceAll('_',' ')
const slug = k => k.slice(0,-6).replaceAll('_','-')
const fmt = v => v === '' ? '—' : Number(v).toFixed(3)
const pct = v => (100*v).toFixed(1)+'%'
const coverage = k => ['truancy_score','home_alone_score','daytime_movement_score'].includes(k) ? k.replace('_score','_coverage') : null
const partial = (r,c) => c && +r[c] > 0 && +r[c] < 1
const gli = 'https://mycroftroark.github.io/global-liberty-index/'
const indicator = k => gli+'indicators/'+slug(k)+'/'
const evidence = (id,k) => gli+'youth.html#country/'+id+'/youth/'+k
const mainMeasures = ['youth_score','core_score','legal_score','voting_score','schooling_score','employment_score','civil_capacity_score']
const fold = s => s.normalize('NFD').replace(/\p{M}/gu,'').toLowerCase().replace(/[^\p{L}\p{N}]/gu,'')
const aliases = {CZE:'Czechia',CIV:'Ivory Coast',GBR:'UK Britain',USA:'United States of America',SWZ:'Eswatini',MMR:'Myanmar',TUR:'Türkiye',COD:'DRC'}
const matches = (r,q) => by.has(q.toUpperCase()) ? r.iso3 === q.toUpperCase() :
  fold(r.country).includes(q) || r.iso3.toLowerCase().startsWith(q) ||
  (aliases[r.iso3] || '').split(' ').some(a => fold(a) === q) || fold(aliases[r.iso3] || '') === q
const select = $('metric'), query = $('query'), filter = $('status'), dialog = $('detail')
for (const k of keys) select.add(new Option(label(k),k))
for (const el of [select,query,filter,$('actions')]) el.hidden = false

// Match the combined index's competition ranks, including its tolerance for numerical noise.
const series = new Map()
function measure(k) {
  if (!series.has(k)) {
    const scored = rows.filter(r => r[k] !== '').sort((a,b) => b[k]-a[k])
    const missing = rows.filter(r => r[k] === '').sort((a,b) => a.country.localeCompare(b.country,'en'))
    const rank = new Map(scored.map(r => [r.iso3, k === 'youth_score' ? +r.youth_rank :
      1 + scored.filter(s => +s[k] > +r[k] + 1e-10).length]))
    series.set(k,{all:[...scored,...missing],count:scored.length,rank})
  }
  return series.get(k)
}
function route(place='rankings') {
  const params = new URLSearchParams()
  if (select.value !== 'youth_score') params.set('metric',slug(select.value))
  if (filter.value !== 'all') params.set('show',filter.value)
  if (query.value.trim()) params.set('q',query.value.trim())
  return '#'+place+(params.toString() ? '?'+params : '')
}
let shown = [], painted, rendered
function display() {
  const k = select.value, q = fold(query.value), c = coverage(k)
  const {all,count,rank} = measure(k)
  filter.querySelector('[value=partial]').hidden = !c
  if (!c && filter.value === 'partial') filter.value = 'all'
  const choices = {all:() => true, scored:r => r[k] !== '', missing:r => r[k] === '', partial:r => partial(r,c)}
  shown = all.filter(r => matches(r,q) && choices[filter.value](r))
  rendered = route()
  $('reset').hidden = filter.value === 'all' && !query.value
  $('download').disabled = !shown.length
  $('tableLink').href = indicator(k)
  $('shareLink').hidden = true
  $('copy').textContent = 'Copy link'
  $('summary').textContent = shown.length+' shown · '+count+' scored · '+(rows.length-count)+' without a score'+
    (c ? ' · '+all.filter(r=>partial(r,c)).length+' partial' : '')
  $('note').hidden = !c
  $('note').textContent = c ? 'Activity coverage shows the share of geographic weight with a score for this measure. Yellow marks partial coverage. Legal coverage spans all 24 facets.' : ''
  $('extra').textContent = c ? 'Activity coverage' : 'Facets / 24'
  $('list').innerHTML = shown.map(r => {
    const id = r.iso3, missing = r[k] === ''
    const score = missing ? 'No score' : '<b aria-hidden="true"><u style="width:'+r[k]*10+'%"></u></b>'+fmt(r[k])
    const extra = c ? '<span class="'+(partial(r,c)?'partial':'')+'">'+pct(r[c])+'</span>' : r.legal_facets_scored
    return '<tr'+(missing?' class="missing"':'')+'><td>'+(rank.get(id) ?? '—')+'</td><td><a href="'+route(id)+'">'+r.country+'</a></td><td>'+score+'</td><td>'+extra+'</td><td>'+pct(r.weighted_legal_coverage)+'</td></tr>'
  }).join('') || '<tr class="empty"><td colspan="5">No matches. Try another name or clear the filters.</td></tr>'
  $('list').closest('.scroll').scrollTop = 0
  document.querySelectorAll('a[href^="#rankings"]').forEach(a => { a.href=route() })
  if (painted !== k) {
    painted = k
    let dots = ''
    $('atlas').innerHTML = Object.entries(world).map(([id,[path,pt]]) => {
      const n = rank.get(id)
      const color = n ? ['#143486','#215da5','#2687b2','#47acbe','#89d0d5','#d6eff1'][Math.floor((n-1)*6/count)] : '#ddd'
      const attr = ' fill="'+color+'" '+(by.has(id)?'data-id="'+id+'"':'')
      if (pt && by.has(id)) dots += '<circle '+attr+' cx="'+pt[0]+'" cy="'+pt[1]+'" r="3"/>'
      return '<path '+attr+' d="'+path+'"/>'
    }).join('')+dots
    $('caption').textContent = label(k)+' · Six groups by rank'
  }
}
function update() {
  display()
  history.replaceState(null,'',route())
}
select.onchange = query.oninput = filter.onchange = update
$('reset').onclick = () => { query.value=''; filter.value='all'; update(); query.focus() }
$('atlas').onpointerover = e => {
  const r = by.get(e.target.dataset.id), k = select.value, c = coverage(k)
  if (r) $('caption').textContent = r.country+' · '+label(k)+' '+fmt(r[k])+(partial(r,c)?' · '+pct(r[c])+' covered':'')
}
$('atlas').onpointerleave = () => { $('caption').textContent=label(select.value)+' · Six groups by rank' }
$('atlas').onclick = e => { if (e.target.dataset.id) location.hash=route(e.target.dataset.id) }

function profile(r) {
  const id = r.iso3, k = select.value, c = coverage(k), {rank,count} = measure(k)
  const source = mainMeasures.includes(k) ? '' : '<a href="'+evidence(id,k)+'">Open source records ↗</a> · '
  const result = r[k] === '' ? 'No score for this measure' : fmt(r[k])+' / 10 · Rank '+rank.get(id)+' of '+count
  const scope = partial(r,c) ? '<p><span class="partial-note">'+pct(r[c])+' of geographic weight covered</span></p>' : ''
  $('profile').innerHTML = '<h2 id="countryName">'+r.country+'</h2><p>Overall rank '+r.youth_rank+' · '+pct(r.weighted_legal_coverage)+' legal coverage</p>'+
    '<div class="selected"><b>'+label(k)+'</b><p>'+result+'</p>'+scope+source+'<a href="'+indicator(k)+'#'+id+'">Indicator table ↗</a></div>'+
    '<p><a href="sources.html?country='+id+'">Trace legal scores and source links</a></p>'+
    '<p><a href="'+gli+'countries/'+id.toLowerCase()+'/#youth">Compare with world medians ↗</a></p>'+
    keys.filter(m => m !== k).map(m => {
      const field=coverage(m)
      const name=mainMeasures.includes(m) ? label(m) : '<a href="'+evidence(id,m)+'">'+label(m)+' ↗</a>'
      return '<div class="measure"><span>'+name+(partial(r,field)?'<br><span class="partial-note">'+pct(r[field])+' covered</span>':'')+'</span><strong>'+fmt(r[m])+'</strong></div>'
    }).join('')
  if (!dialog.open) dialog.showModal()
  dialog.scrollTop=0
}
function read() {
  const [place,raw] = location.hash.slice(1).split('?')
  const r = by.get(place)
  const closing = !r && dialog.open
  if (closing) dialog.close()
  if (!r && place !== 'rankings' && painted) return
  const params = new URLSearchParams(raw)
  select.value = keys.find(k => slug(k) === params.get('metric')) || 'youth_score'
  filter.value = params.get('show')
  if (!filter.value) filter.value='all'
  query.value = (params.get('q') || '').slice(0,80)
  const changed = rendered !== route()
  if (changed) display()
  if (r) profile(r)
  else if (place === 'rankings' && raw && !closing) $('rankings').scrollIntoView()
}
dialog.onclose = () => {
  if (by.has(location.hash.slice(1).split('?')[0])) {
    history.replaceState(null,'',route())
    if (document.activeElement === document.body) $('rankings').scrollIntoView()
  }
}
$('copy').onclick = async () => {
  const link = new URL(route(),location.href).href
  try { await navigator.clipboard.writeText(link); $('copy').textContent='Copied' }
  catch { $('shareLink').hidden=false; $('shareLink').value=link; $('shareLink').select() }
}
$('download').onclick = () => {
  const k = select.value, c = coverage(k), {rank} = measure(k)
  const data = [['edition','iso3','country','rank',k,...(c?[c]:[]),'legal_facets_scored','weighted_legal_coverage','indicator_url'],
    ...shown.map(r => ['2026.2',r.iso3,r.country,rank.get(r.iso3) ?? '',r[k],...(c?[r[c]]:[]),r.legal_facets_scored,r.weighted_legal_coverage,indicator(k)+'#'+r.iso3])]
  const csv = data.map(row => row.map(v => '"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n')+'\r\n'
  const a=document.createElement('a')
  a.href=URL.createObjectURL(new Blob(['\ufeff'+csv],{type:'text/csv;charset=utf-8'}))
  a.download='YRI-2026.2-'+slug(k)+'-'+filter.value+'.csv'
  a.click()
  setTimeout(() => URL.revokeObjectURL(a.href),5000)
}
window.onhashchange=read
read()
