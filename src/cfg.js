var CFG={
rosario:{cols:[["Campo","Floor","#FF0000"],["Platea baja","Lower stands","#8DCF50"],["Lounge y espacio de experiencia","Lounge and experience space","#E8DC00"],["Palcos (26)","Boxes (26)","#FF00A6"]],extra:[["Visión restringida","Restricted view"],518],cfg:[
   {t:["Full arena","Full arena"],plan:"ros-plano-s1",ar:"4386/2447",r:[[6142,2852],[3572,3572],[120,120],[312,312]],vr:true},
   {t:["Arena 1","Arena 1"],plan:"ros-plano-s2",ar:"4400/2456",r:[[4697,2104],[2838,2838],[120,120],[312,312]]},
   {t:["Arena 2","Arena 2"],plan:"ros-plano-s3",ar:"4441/2475",r:[[3066,1384],[2124,2124],[120,120],[312,312]]},
   {t:["Arena 3","Arena 3"],plan:"ros-plano-s4",ar:"4441/2475",r:[[1953,890],[1408,1408],[120,120],[312,312]]}
]},
cordoba:{cols:[["Campo","Floor","#FF0000"],["Platea baja","Lower stands","#8DCF50"],["Platea alta","Upper stands","#0070C0"],["Lounges (2)","Lounges (2)","#E8DC00"],["Bar lounge lateral","Side bar lounge","#7030A0"],["Palcos (36)","Boxes (36)","#FF00A6"]],extra:null,cfg:[
   {t:["Full arena","Full arena"],plan:"cba-plano-s1",ar:"4441/2475",r:[[5659,2960],[3331,3331],[2269,2269],[216,216],[196,196],[384,384]]},
   {t:["Full arena sin platea alta","Full arena, no upper stands"],plan:"cba-plano-s2",ar:"4441/2475",r:[[5659,2960],[3331,3331],null,[216,216],[196,196],[384,384]]},
   {t:["Arena 1","Arena 1"],plan:"cba-plano-s3",ar:"4400/2456",r:[[2282,1144],[2008,2008],[1639,1639],[216,216],null,[384,384]]},
   {t:["Arena 2","Arena 2"],plan:"cba-plano-s4",ar:"4400/2456",r:[[2282,1144],[2008,2008],null,[216,216],null,[384,384]]}
]},
palermo:{cols:[["Campo","Floor",""],["Platea","Stalls",""],["Platea accesible","Accessible seating",""],["Lounges VIP (3)","VIP lounges (3)",""],["Palcos (30)","Boxes (30)",""]],extra:null,cfg:[
   {t:["Show de pie","Standing show"],plan:"mh-cfg-pie",ar:"2400/1500",r:[[2400,1250],[258,258],[22,22],[330,330],[290,290]]},
   {t:["Show sentado","Seated show"],plan:"mh-cfg-sala",ar:"2400/1500",r:[[2400,1250],[258,258],[22,22],[330,330],[290,290]]}
]}};
function bi(a,b){return '<span class="es">'+esc(a)+'</span><span class="en">'+esc(b)+'</span>'}
function num(n){return '<span class="es">'+n.toLocaleString('es-AR')+'</span><span class="en">'+n.toLocaleString('en-US')+'</span>'}
function sum(rows,i){var s=0;rows.forEach(function(r){if(r)s+=r[i]});return s}
function renderCfg(vid,i){
  var v=CFG[vid],c=v.cfg[i],el=document.getElementById('cfg-'+vid);
  var rows=c.r.map(function(r,j){var col=v.cols[j];return '<tr><td>'+(col[2]?'<span class="sw" style="background:'+col[2]+'"></span>':'')+bi(col[0],col[1])+'</td>'+(r?'<td>'+num(r[0])+'</td><td>'+num(r[1])+'</td>':'<td class="off">'+bi('Cerrado','Closed')+'</td><td class="off">'+bi('Cerrado','Closed')+'</td>')+'</tr>'}).join('');
  var tp=sum(c.r,0),ts=sum(c.r,1),foot='<tr><td>Total</td><td>'+num(tp)+'</td><td>'+num(ts)+'</td></tr>';
  if(c.vr&&v.extra){rows+='<tr class="extra"><td><span class="sw" style="background:#E8732C"></span>'+bi(v.extra[0][0],v.extra[0][1])+'</td><td>'+num(v.extra[1])+'</td><td>'+num(v.extra[1])+'</td></tr>';
    foot+='<tr class="extra"><td>'+bi('Total con visión restringida','Total incl. restricted view')+'</td><td>'+num(tp+v.extra[1])+'</td><td>'+num(ts+v.extra[1])+'</td></tr>'}
  el.innerHTML='<div><h3>'+(i+1)+' · '+bi(c.t[0],c.t[1])+'</h3><table class="t"><thead><tr><th>'+bi('Sector','Section')+'</th><th>'+bi('De pie','Standing')+'</th><th>'+bi('Sentado','Seated')+'</th></tr></thead><tbody>'+rows+'</tbody><tfoot>'+foot+'</tfoot></table></div>'+
    '<figure class="cplan" data-zoom'+(c.ar?' style="aspect-ratio:'+c.ar+';width:100%;height:auto;max-height:58vh"':'')+'><img src="fotos/'+c.plan+'.jpg" alt="Plano '+esc(c.t[0])+'"></figure>';
}
document.querySelectorAll('.tabs[data-v]').forEach(function(t){var vid=t.dataset.v;t.innerHTML=CFG[vid].cfg.map(function(c,i){return '<button type="button" role="tab" data-i="'+i+'" aria-selected="'+(i===0)+'">'+(i+1)+' · '+bi(c.t[0],c.t[1])+'</button>'}).join('');
 t.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;t.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-selected',x===b)});renderCfg(vid,+b.dataset.i)});renderCfg(vid,0)});
