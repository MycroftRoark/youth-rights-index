const $=id=>document.getElementById(id),by=Object.fromEntries(rows.map(r=>[r.iso3,r])),keys=Object.keys(rows[0]).filter(k=>k.endsWith('_score')),label=k=>({youth_score:'Overall',legal_score:'Legal autonomy',core_score:'Core'}[k]||k[0].toUpperCase()+k.slice(1,-6).replaceAll('_',' ')),fmt=x=>x===''?'—':Number(x).toFixed(3),pct=x=>(100*x).toFixed(1)+'%'
for(const k of keys)$('metric').add(new Option(label(k),k))
function display(){
 const k=$('metric').value,q=$('query').value.trim().toLowerCase(),all=rows.filter(r=>r[k]!=='').sort((a,b)=>b[k]-a[k]),rank=r=>k==='youth_score'?r.youth_rank:1+all.findIndex(a=>a[k]===r[k]),matches=all.filter(r=>(r.country+' '+r.iso3).toLowerCase().includes(q))
 $('summary').textContent=matches.length+' shown · '+all.length+' of 184 scored for '+label(k).toLowerCase()
 $('list').innerHTML=matches.map(r=>'<tr><td>'+rank(r)+'</td><td><a href="#'+r.iso3+'">'+r.country+'</a></td><td><b><u style="width:'+r[k]*10+'%"></u></b>'+fmt(r[k])+'</td><td>'+r.legal_facets_scored+'</td><td>'+pct(r.weighted_legal_coverage)+'</td></tr>').join('')
 $('list').closest('.scroll').scrollTop=0
 let dots=''
 $('atlas').innerHTML=Object.entries(world).map(([id,[path,pt]])=>{
 const r=by[id],color=r&&r[k]!==''?['#143486','#215da5','#2687b2','#47acbe','#89d0d5','#d6eff1'][Math.floor((rank(r)-1)*6/all.length)]:'#ddd',attr=' fill="'+color+'" '+(r?'data-id="'+id+'"':'')
 if(pt&&r)dots+='<circle '+attr+' cx="'+pt[0]+'" cy="'+pt[1]+'" r="3"/>'
 return '<path '+attr+' d="'+path+'"/>'
 }).join('')+dots
 $('caption').textContent=label(k)+' · Six groups by rank'
}
$('atlas').onpointerover=e=>{let r=by[e.target.dataset.id];if(r)$('caption').textContent=r.country+' · '+label($('metric').value)+' '+fmt(r[$('metric').value])}
$('atlas').onclick=e=>{if(e.target.dataset.id)location.hash=e.target.dataset.id}
$('metric').onchange=$('query').oninput=display
function show(){let r=by[location.hash.slice(1)];if(!r)return $('detail').close()
$('profile').innerHTML='<h2>'+r.country+'</h2><p>Overall rank '+r.youth_rank+' · '+pct(r.weighted_legal_coverage)+' legal coverage</p><p><a href="https://mycroftroark.github.io/global-liberty-index/countries/'+r.iso3.toLowerCase()+'/#youth">Compare with world medians →</a></p>'+keys.map(k=>'<div><strong>'+fmt(r[k])+'</strong>'+label(k)+'</div>').join('')
$('detail').showModal();$('detail').scrollTop=0}
$('detail').onclose=()=>{if(by[location.hash.slice(1)])history.replaceState(null,'','#rankings')}
window.onhashchange=show;display();show()
