let graph=null,last=null,currentView='planner';
const $=id=>document.getElementById(id);
async function api(path,opts){const r=await fetch(path,opts); if(!r.ok) throw new Error((await r.json()).message||'Request failed'); return r.json()}
function setView(v){currentView=v;document.querySelectorAll('.view').forEach(x=>x.classList.remove('active'));$(v).classList.add('active');document.querySelectorAll('.rail button,.tab').forEach(b=>b.classList.toggle('active',b.dataset.view===v));$('viewLabel').textContent=v==='planner'?'CURRENT DESTINATION':v.toUpperCase(); if(v==='analytics') drawCharts(); if(v==='history') drawHistory(); if(v==='reports') drawReport();}
document.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>setView(b.dataset.view));
$('traffic').oninput=()=> $('trafficLabel').textContent=Number($('traffic').value).toFixed(1)+'x';
$('turn').oninput=()=> $('turnLabel').textContent=$('turn').value+' min';
$('find').onclick=compute; $('refresh').onclick=compute; $('center').onclick=()=>drawMap();
$('csv').onchange=async e=>{const f=e.target.files[0]; if(!f)return; const fd=new FormData(); fd.append('file',f); try{const res=await api('/api/upload',{method:'POST',body:fd}); $('uploadMsg').textContent=`${res.message}: ${res.nodes} nodes, ${res.edges} edges`; await loadGraph(); await compute();}catch(err){$('uploadMsg').textContent=err.message}}
async function loadGraph(){graph=await api('/api/graph'); const s=$('source'),d=$('destination'); s.innerHTML=d.innerHTML=''; graph.nodes.forEach(n=>{s.add(new Option(n,n));d.add(new Option(n,n));}); if(graph.nodes.length>1){s.value=graph.nodes[0];d.value=graph.nodes[graph.nodes.length-1];} $('datasetMeta').textContent=`${graph.nodes.length} nodes • ${graph.edges.length} roads loaded`; drawMap();}
async function compute(){if(!graph) return; try{last=await api('/api/route',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({source:$('source').value,destination:$('destination').value,mode:$('mode').value,algorithm:$('algorithm').value,traffic_multiplier:Number($('traffic').value),turn_penalty:Number($('turn').value),avoid_tolls:$('avoid').checked})}); $('title').textContent=$('destination').value; drawMap(); drawSummary(); if(currentView==='analytics') drawCharts();}catch(e){alert(e.message)}}
function drawMap(){const svg=$('map'); svg.innerHTML=''; if(!graph)return; const pos=graph.positions; graph.edges.forEach(e=>line(pos[e.source],pos[e.destination],'edge')); if(last){for(let i=0;i<last.path.length-1;i++) line(pos[last.path[i]],pos[last.path[i+1]],'route')}
 graph.nodes.forEach(n=>{const p=pos[n]; const c=document.createElementNS('http://www.w3.org/2000/svg','circle'); c.setAttribute('cx',p.x);c.setAttribute('cy',p.y);c.setAttribute('r',1.35);c.setAttribute('class','node '+(last&&last.path.includes(n)?'active':'')); svg.appendChild(c); const t=document.createElementNS('http://www.w3.org/2000/svg','text'); t.setAttribute('x',p.x+1.8);t.setAttribute('y',p.y+.8);t.setAttribute('class','label');t.textContent=n;svg.appendChild(t);});
 function line(a,b,cls){if(!a||!b)return; const l=document.createElementNS('http://www.w3.org/2000/svg','line'); l.setAttribute('x1',a.x);l.setAttribute('y1',a.y);l.setAttribute('x2',b.x);l.setAttribute('y2',b.y);l.setAttribute('class',cls); svg.appendChild(l)} }
function drawSummary(){if(!last)return; $('summary').innerHTML=`<div><h4>${last.path.join(' → ')}</h4><span class="badge">${last.algorithm}</span></div><div><small>From</small><b>${$('source').value}</b></div><div><small>To</small><b>${$('destination').value}</b></div><div><small>Distance</small><b>${last.distance} km</b></div><div><small>ETA</small><b>${last.eta} min</b></div><div><small>Cost</small><b>₹${last.cost}</b></div>`;}
function bar(label,val,max,suffix='',lime=false){return `<div class="chartRow"><b>${label}</b><div class="track"><div class="fill ${lime?'lime':''}" style="width:${Math.min(100,val/max*100)}%"></div></div><span>${val}${suffix}</span></div>`}
function drawCharts(){
 if(!last){
   $('modeChart').innerHTML='Run a route first.';
   $('algoStats').innerHTML='Run Dijkstra or A* first.';
   $('trafficChart').innerHTML='Run a route first.';
   $('metricBars').innerHTML='Run a route first.';
   return;
 }
 const max=Math.max(...last.alternatives.map(a=>a.eta),1);
 $('modeChart').innerHTML=last.alternatives.map(a=>bar(a.mode,a.eta,max,' min',a.mode===last.mode)).join('');
 $('algoStats').innerHTML=`<div class="statGrid"><div class="stat"><small>Algorithm</small><br><b>${last.algorithm}</b></div><div class="stat"><small>Nodes explored</small><br><b>${last.nodesExplored}</b></div><div class="stat"><small>Runtime</small><br><b>${last.runtimeMs}</b> ms</div></div>`;
 const t1=Math.max(1, Math.round(last.eta));
 const t15=Math.round(last.eta*1.5);
 const t2=Math.round(last.eta*2);
 $('trafficChart').innerHTML=bar('1.0x traffic',t1,t2,' min',true)+bar('1.5x traffic',t15,t2,' min')+bar('2.0x traffic',t2,t2,' min');
 const m=Math.max(last.distance,last.eta,last.cost,1);
 $('metricBars').innerHTML=bar('Distance',last.distance,m,' km',true)+bar('ETA',last.eta,m,' min')+bar('Cost',last.cost,m,' ₹');
}
function drawHistory(){api('/api/graph').then(g=>{$('historyList').innerHTML=(g.history.length?g.history:[{path:'No searches yet',distance:'-',eta:'-',cost:'-'}]).map(h=>`<div class="histItem"><b>${h.path}</b><span>${h.distance} km • ${h.eta} min • ₹${h.cost}</span></div>`).join('')})}
function drawReport(){if(!last){$('reportBox').textContent='Run a route to generate report.';return;} $('reportBox').textContent=`INTELLIGENT ROUTE PLANNER REPORT\n\nSource: ${$('source').value}\nDestination: ${$('destination').value}\nRoute Mode: ${last.mode}\nAlgorithm: ${last.algorithm}\n\nOptimal Path:\n${last.path.join(' -> ')}\n\nTotal Distance: ${last.distance} km\nETA: ${last.eta} min\nCost: ₹${last.cost}\nStops: ${last.stops}\nNodes Explored: ${last.nodesExplored}\nRuntime: ${last.runtimeMs} ms\n\nBFS Traversal:\n${last.bfs.join(' -> ')}\n\nDFS Traversal:\n${last.dfs.join(' -> ')}`;}
loadGraph().then(compute);
