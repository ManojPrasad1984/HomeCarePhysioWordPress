(function(){
var D={"maps":{"mid":{"W":800,"H":760,"sea":false,"land":"M0.0 760.0 L0.0 0.0 L800.0 0.0 L800.0 760.0 L0.0 760.0Z","grid":"M0.0 656.8L800.0 656.8M0.0 484.5L800.0 484.5M0.0 311.8L800.0 311.8M0.0 138.7L800.0 138.7M105.3 760.0L105.3 0.0M315.8 760.0L315.8 0.0M526.3 760.0L526.3 0.0M736.8 760.0L736.8 0.0","labels":[[6,651.8,"52.3°N"],[6,479.5,"52.4°N"],[6,306.8,"52.5°N"],[6,133.7,"52.6°N"],[110.3,752,"2.4°W"],[320.8,752,"2.2°W"],[531.3,752,"2.0°W"],[741.8,752,"1.8°W"]],"km":0.0644,"ring":[628.8,347.1,77.6,155.2,232.8],"pins":[[0,604.0,306.1],[1,597.1,476.6],[2,636.1,421.9],[3,393.3,162.7],[4,370.7,387.5],[5,434.9,297.1],[6,514.3,109.6],[7,612.8,670.9],[8,248.8,502.5]],"coast":""},"sco":{"W":800,"H":499,"sea":true,"land":"M0.0 204.2 L67.5 209.9 L96.2 229.6 L70.0 208.4 L0.0 186.4 L0.0 0.0 L779.2 0.0 L734.6 40.4 L720.8 89.3 L667.5 94.5 L649.2 113.2 L612.5 119.1 L610.8 137.0 L522.5 93.0 L509.1 93.0 L508.3 104.2 L465.8 101.2 L385.4 38.1 L390.8 54.2 L409.4 58.7 L442.9 86.0 L451.6 119.9 L470.4 112.8 L468.3 137.7 L508.3 124.3 L555.0 144.4 L614.2 151.9 L634.1 141.4 L658.3 163.0 L726.6 159.3 L719.2 149.6 L775.8 191.4 L800.0 182.9 L800.0 499.0 L0.0 499.0 L0.0 204.2ZM0.0 27.6 L49.3 77.9 L47.9 96.3 L15.7 116.5 L18.2 138.3 L0.0 121.0 L0.0 27.6Z","coast":"M67.5 209.9 L96.2 229.6 L70.0 208.4M734.6 40.4 L720.8 89.3 L667.5 94.5 L649.2 113.2 L612.5 119.1 L610.8 137.0 L522.5 93.0 L509.1 93.0 L508.3 104.2 L465.8 101.2 L385.4 38.1 L390.8 54.2 L409.4 58.7 L442.9 86.0 L451.6 119.9 L470.4 112.8 L468.3 137.7 L508.3 124.3 L555.0 144.4 L614.2 151.9 L634.1 141.4 L658.3 163.0 L726.6 159.3 L719.2 149.6 L775.8 191.4M49.3 77.9 L47.9 96.3 L15.7 116.5 L18.2 138.3","grid":"M0.0 499.0L800.0 499.0M0.0 410.4L800.0 410.4M0.0 321.6L800.0 321.6M0.0 232.6L800.0 232.6M0.0 143.3L800.0 143.3M0.0 53.8L800.0 53.8M110.0 499.0L110.0 0.0M310.0 499.0L310.0 0.0M510.0 499.0L510.0 0.0M710.0 499.0L710.0 0.0","labels":[[6,494.0,"55.6°N"],[6,405.4,"55.7°N"],[6,316.6,"55.8°N"],[6,227.6,"55.9°N"],[6,138.3,"56.0°N"],[6,48.8,"56.1°N"],[115.0,491,"4.4°W"],[315.0,491,"4.0°W"],[515.0,491,"3.6°W"],[715.0,491,"3.2°W"]],"km":0.1249,"ring":null,"pins":[[9,141.6,251.6],[10,276.0,318.1],[11,724.2,182.0]]}},"clin":[["Handsworth","Birmingham & West Midlands","mid"],["Kings Norton","Birmingham & West Midlands","mid"],["Kings Heath","Birmingham & West Midlands","mid"],["Wolverhampton","Birmingham & West Midlands","mid"],["Stourbridge","Birmingham & West Midlands","mid"],["Dudley","Birmingham & West Midlands","mid"],["Bloxwich","Birmingham & West Midlands","mid"],["Redditch","Worcestershire","mid"],["Kidderminster","Worcestershire","mid"],["Glasgow","Scotland","sco"],["Bothwell","Scotland","sco"],["Edinburgh","Scotland","sco"]]};
var C=D.clin.map(function(a,i){return {i:i,n:a[0],r:a[1],p:a[2]}});
var LEFT={'Dudley':1,'Stourbridge':1,'Wolverhampton':1,'Kings Norton':1,'Edinburgh':1};
var list=document.getElementById('area-list'),box=document.getElementById('area-map');if(!list||!box)return;
function esc(t){return String(t).replace(/[&<>"]/g,function(m){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]})}
var regions=[],by={};C.forEach(function(c){if(!by[c.r]){by[c.r]=[];regions.push(c.r)}by[c.r].push(c)});
var html='';
regions.forEach(function(r){html+='<h3 class="creg">'+esc(r)+'</h3>';by[r].forEach(function(c){
html+='<div class="cl" role="listitem"><button type="button" class="clb" data-i="'+c.i+'"><span class="cln">'+(c.i+1)+'</span><span><b>'+esc(c.n)+'</b><small>Home visits available</small></span></button><a class="cldir" href="#enquiry-form">Book a visit</a></div>'})});
list.innerHTML=html;
var TABS={mid:'West Midlands & Worcestershire',sco:'Scotland'};
box.innerHTML='<div class="mtabs" role="tablist" aria-label="Choose an area"></div><div class="mstage"></div><div class="minfo" aria-live="polite"></div>';
var tabs=box.querySelector('.mtabs'),stage=box.querySelector('.mstage'),info=box.querySelector('.minfo');
Object.keys(TABS).forEach(function(k){var n=C.filter(function(c){return c.p===k}).length;
tabs.insertAdjacentHTML('beforeend','<button type="button" role="tab" class="mtab" data-k="'+k+'">'+esc(TABS[k])+' <i>'+n+'</i></button>')});
var cur='';
function svg(k){var M=D.maps[k],s='<svg viewBox="0 0 '+M.W+' '+M.H+'" role="group" aria-label="Map of areas we cover in '+esc(TABS[k])+'" xmlns="http://www.w3.org/2000/svg">';
s+='<rect class="m-sea'+(M.sea?'':' m-none')+'" width="'+M.W+'" height="'+M.H+'"/>';
if(M.sea)s+='<path class="m-land" d="'+M.land+'"/><path class="m-coast" d="'+M.coast+'"/>';
s+='<path class="m-grid" d="'+M.grid+'"/>';
M.labels.forEach(function(l){s+='<text class="m-gl" x="'+l[0]+'" y="'+l[1]+'">'+l[2]+'</text>'});
if(M.ring){var r=M.ring;[2,3,4].forEach(function(j){s+='<circle class="m-ring" cx="'+r[0]+'" cy="'+r[1]+'" r="'+r[j]+'"/>'});
s+='<text class="m-rl" x="'+(r[0]+r[3]*.707+6)+'" y="'+(r[1]-r[3]*.707)+'">10 km</text><text class="m-city" x="'+r[0]+'" y="'+(r[1]+4)+'" text-anchor="middle">BIRMINGHAM</text>'}
var bar=Math.round(10/M.km);s+='<g class="m-scale" transform="translate('+(M.W-bar-24)+' '+(M.H-30)+')"><path d="M0 0v8h'+bar+'v-8"/><text x="'+(bar/2)+'" y="-6" text-anchor="middle">10 km</text></g>';
s+='<g class="m-north" transform="translate(34 34)"><circle r="17"/><path d="M0-10L5 6 0 2-5 6z"/><text y="30" text-anchor="middle">N</text></g>';
M.pins.forEach(function(p){var c=C[p[0]],w=Math.round(c.n.length*8.2+18),lx=LEFT[c.n]?-(w+22):22;
s+='<g class="m-pin" data-i="'+c.i+'" tabindex="0" role="button" aria-label="'+esc(c.n)+'" transform="translate('+p[1]+' '+p[2]+')"><circle class="halo" r="27"/><rect class="lb" x="'+lx+'" y="-14" width="'+w+'" height="28" rx="14"/><text class="lt" x="'+(lx+w/2)+'" y="1" text-anchor="middle">'+esc(c.n)+'</text><circle class="pb" r="16"/><text class="n" y="1">'+(c.i+1)+'</text></g>'});
return s+'</svg>'}
function show(i,scroll){var c=C[i];
if(c.p!==cur){cur=c.p;stage.innerHTML=svg(cur);[].forEach.call(tabs.children,function(t){t.setAttribute('aria-selected',t.getAttribute('data-k')===cur?'true':'false')})}
[].forEach.call(stage.querySelectorAll('.m-pin'),function(g){g.classList.toggle('on',+g.getAttribute('data-i')===i)});
var on=stage.querySelector('.m-pin.on');if(on)on.parentNode.appendChild(on);
[].forEach.call(list.querySelectorAll('.clb'),function(b){b.classList.toggle('on',+b.getAttribute('data-i')===i)});
info.innerHTML='<span class="cln">'+(i+1)+'</span><span class="mi"><b>'+esc(c.n)+'</b><small>'+esc(c.r)+' · Home visits available</small></span><a class="cldir big" href="#enquiry-form">Book a home visit &rarr;</a>';
if(scroll&&window.innerWidth<900)box.scrollIntoView({behavior:'smooth',block:'center'})}
tabs.addEventListener('click',function(e){var t=e.target.closest('.mtab');if(!t)return;var k=t.getAttribute('data-k');show(C.filter(function(c){return c.p===k})[0].i)});
stage.addEventListener('click',function(e){var g=e.target.closest('.m-pin');if(g)show(+g.getAttribute('data-i'))});
stage.addEventListener('keydown',function(e){if(e.key!=='Enter'&&e.key!==' ')return;var g=e.target.closest('.m-pin');if(g){e.preventDefault();show(+g.getAttribute('data-i'))}});
list.addEventListener('click',function(e){var b=e.target.closest('.clb');if(b)show(+b.getAttribute('data-i'),true)});
show(0);
})();
