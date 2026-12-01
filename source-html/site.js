(function(){
  var b=document.getElementById('burger'),m=document.getElementById('menu');
  if(b&&m){b.addEventListener('click',function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}
  var f=document.getElementById('enquiry-form');
  if(f){f.addEventListener('submit',function(e){e.preventDefault();var n=document.getElementById('form-note');
    if(n){n.hidden=false;n.textContent='Template preview: this form is not connected to a mailbox yet, so nothing was sent. Please call 0333 339 9024 to arrange your visit.';}});}
})();
(function(){var vs=[].slice.call(document.querySelectorAll('video[data-auto]'));if(!vs.length)return;
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
function pl(v){var p=v.play();if(p&&p.catch)p.catch(function(){})}
if('IntersectionObserver' in window){var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)pl(e.target);else e.target.pause()})},{threshold:.25});vs.forEach(function(v){o.observe(v)})}else{vs.forEach(pl)}})();
/* FAQ page: live search, and open a question when its section is linked to */
(function(){var q=document.getElementById('faq-q');if(!q)return;
var cats=[].slice.call(document.querySelectorAll('.fcat')),none=document.getElementById('faq-none');
function run(){var t=q.value.trim().toLowerCase(),any=false;
cats.forEach(function(c){var n=0;[].slice.call(c.querySelectorAll('.fq')).forEach(function(d){var hit=!t||d.textContent.toLowerCase().indexOf(t)>-1;d.hidden=!hit;if(hit)n++;if(t&&hit)d.open=true;if(!t)d.open=false});c.hidden=!n;if(n)any=true});
if(none)none.hidden=any||!t}
q.addEventListener('input',run);})();
/* Contact page: tick the free triage call box when the visitor came from a "free triage call" button */
(function(){var c=document.getElementById('f-triage');if(c&&/[?&]triage=1/.test(location.search))c.checked=true;})();
/* Home page: scroll reveal and the interactive 3-step plan */
(function(){
  var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var rv=[].slice.call(document.querySelectorAll('.rv'));
  if(rv.length){
    if(!('IntersectionObserver' in window)||rm){rv.forEach(function(e){e.classList.add('in')});}
    else{var o=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');o.unobserve(e.target)}})},{threshold:.2});rv.forEach(function(e){o.observe(e)});}
  }
  var ol=document.querySelector('.jr-steps');if(!ol)return;
  var li=[].slice.call(ol.children),cur=0,t=null,hover=false;
  function set(i){cur=i;li.forEach(function(x,k){var on=k===i;x.classList.toggle('on',on);x.classList.toggle('done',k<i);x.querySelector('button').setAttribute('aria-expanded',on?'true':'false')});ol.style.setProperty('--p',i/(li.length-1));}
  li.forEach(function(x,k){x.querySelector('button').addEventListener('click',function(){set(k);restart()})});
  function restart(){if(t)clearInterval(t);if(rm)return;t=setInterval(function(){if(!hover)set((cur+1)%li.length)},4500)}
  ol.addEventListener('mouseenter',function(){hover=true});ol.addEventListener('mouseleave',function(){hover=false});
  ol.addEventListener('focusin',function(){hover=true});ol.addEventListener('focusout',function(){hover=false});
  set(0);
  if('IntersectionObserver' in window&&!rm){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)restart();else if(t){clearInterval(t);t=null}})},{threshold:.3}).observe(ol)}
})();
/* Home page: free-triage / guarantee tabs */
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.lp-tabs [role=tab]')),dlg=document.querySelector('.lp-dialog');if(!tabs.length||!dlg)return;
  var panes=[].slice.call(dlg.querySelectorAll('.lp-pane')),cur=0,t=null,hover=false;
  var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function set(i,focus){cur=i;tabs.forEach(function(b,k){var on=k===i;b.classList.toggle('on',on);b.setAttribute('aria-selected',on?'true':'false');b.tabIndex=on?0:-1;});
    panes.forEach(function(p,k){var on=k===i;p.hidden=!on;p.classList.toggle('on',on)});dlg.setAttribute('data-tab',i+1);if(focus)tabs[i].focus();}
  tabs.forEach(function(b,k){b.addEventListener('click',function(){set(k);restart()});
    b.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();set((k+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length,true);restart()}})});
  function restart(){if(t)clearInterval(t);if(rm)return;t=setInterval(function(){if(!hover)set((cur+1)%tabs.length)},6500)}
  var box=dlg.parentNode.querySelector('.lp-tabs');
  [dlg,box].forEach(function(e){e.addEventListener('mouseenter',function(){hover=true});e.addEventListener('mouseleave',function(){hover=false});e.addEventListener('focusin',function(){hover=true});e.addEventListener('focusout',function(){hover=false})});
  restart();
})();

/* Fit the home hero to any laptop / desktop screen (scales with viewport, no cut-off) */
(function(){
  var lp=document.querySelector('.lp'),grid=lp&&lp.querySelector('.lp-grid');
  if(!grid||!window.matchMedia)return;
  var raf;
  function fit(){
    if(window.innerWidth<1101){grid.style.zoom='';lp.style.padding='';return}
    lp.style.padding='26px 0 30px';
    var top=lp.getBoundingClientRect().top+window.pageYOffset;
    var avail=window.innerHeight-top-70;
    var s=1,i,h;
    for(i=0;i<6;i++){
      grid.style.zoom=s;
      h=grid.getBoundingClientRect().height;
      var next=s*avail/h;
      next=Math.max(.8,Math.min(1.15,next));
      if(Math.abs(next-s)<.01)break;
      s=next;
    }
    grid.style.zoom=s.toFixed(3);
  }
  function req(){cancelAnimationFrame(raf);raf=requestAnimationFrame(fit)}
  window.addEventListener('resize',req);
  window.addEventListener('load',fit);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
  fit();
})();
