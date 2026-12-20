(function(){
  var b=document.getElementById('burger'),m=document.getElementById('menu');
  if(b&&m){b.addEventListener('click',function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}
  /* Contact form: on WordPress it posts to admin-ajax (window.HCP_FORM set by the theme); on the static site it opens an email */
  var f=document.getElementById('enquiry-form');
  if(f){f.addEventListener('submit',function(e){e.preventDefault();
    var n=document.getElementById('form-note'),btn=f.querySelector('button[type=submit]');
    function v(id){var x=document.getElementById(id);return x?(x.type==='checkbox'?(x.checked?'yes':''):x.value.trim()):''}
    function say(t,ok){if(n){n.hidden=false;n.textContent=t;n.className='note '+(ok?'ok':'err')}}
    var d={name:v('f-name'),mobile:v('f-mobile'),email:v('f-email'),visit:v('f-visit'),service:v('f-service'),message:v('f-msg'),triage:v('f-triage'),website:v('f-website')};
    if(!d.name||!d.mobile||!d.email){say('Please fill in your name, mobile and email.');return}
    if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email)){say('Please check your email address.');return}
    var cfg=document.getElementById('hcp-cfg'),EM=(cfg&&cfg.dataset.email)||'admins@homecarephysio.co.uk',PH=(cfg&&cfg.dataset.phone)||'0333 339 9024';
    var H=window.HCP_FORM;
    if(!H){var body='Name: '+d.name+'\nMobile: '+d.mobile+'\nEmail: '+d.email+'\nVisit type: '+d.visit+'\nService: '+d.service+'\nFree triage call: '+(d.triage||'no')+'\n\n'+d.message;
      location.href='mailto:'+EM+'?subject='+encodeURIComponent('Website enquiry from '+d.name)+'&body='+encodeURIComponent(body);
      say('Your email app should open with your enquiry. If it does not, please call '+PH+'.',true);return}
    var fd=new FormData();fd.append('action','hcp_enquiry');fd.append('nonce',H.nonce);Object.keys(d).forEach(function(k){fd.append(k,d[k])});
    if(btn)btn.disabled=true;
    fetch(H.url,{method:'POST',body:fd,credentials:'same-origin'}).then(function(r){return r.json()}).then(function(j){
      if(j&&j.success){say('Thank you, '+d.name+'. We have received your enquiry and will be in touch soon.',true);f.reset()}
      else say((j&&j.data&&j.data.message)||('Sorry, something went wrong. Please call '+PH+' or email '+EM+'.'));
    }).catch(function(){say('Sorry, something went wrong. Please call '+PH+' or email '+EM+'.')}).then(function(){if(btn)btn.disabled=false});
  });}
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
      next=Math.max(1,Math.min(1.15,next)); // never shrink the hero text below its normal size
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

/* Help widget: quick enquiry by WhatsApp / email, and a simple FAQ chat assistant.
   Contact details come from #hcp-cfg in the footer (WhatsApp button shows only when data-whatsapp is set). */
(function(){
  if(document.getElementById('hcp-help'))return;
  var cfg=document.getElementById('hcp-cfg'),d=cfg?cfg.dataset:{};
  var PHONE=d.phone||'0333 339 9024',TEL=d.tel||'+443333399024',EMAIL=d.email||'admins@homecarephysio.co.uk',WA=(d.whatsapp||'').replace(/[^0-9]/g,'');
  var base=(window.HCP_HOME_URL||'');
  // On WordPress (HCP_HOME_URL set by the theme) "pricing.html#x" becomes "<home>/pricing/#x"
  function url(p){if(!base)return p;var m=p.match(/^([\w-]+)\.html(.*)$/);if(!m)return p;var sl={index:'',about:'about-us'}[m[1]];sl=sl==null?m[1]+'/':(sl?sl+'/':'');
    var r=m[2]||'';if(r.charAt(0)==='?'||r.charAt(0)==='#')return base.replace(/\/$/,'')+'/'+sl+r;return base.replace(/\/$/,'')+'/'+sl}
  function el(t,c,txt){var e=document.createElement(t);if(c)e.className=c;if(txt!=null)e.textContent=txt;return e}
  var I={chat:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12Z"/></svg>',
    x:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    wa:'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3Z"/></svg>',
    mail:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>'};

  var KB=[
    {k:['price','cost','fee','charge','how much','£','pay'],a:'Your initial home assessment is £120 (up to 60 minutes). Follow-up visits are £110 for 45 minutes or £120 for 60 minutes. Packages of 5 or 10 follow-up visits save 5% or 10%.',l:['See all prices','pricing.html']},
    {k:['package','orthopaedic','orthopedic','replacement','knee','hip','surgery','operation','post-op','spinal'],a:'Our post-operative orthopaedic package is 6 home physiotherapy sessions for £650, for recovery after knee, hip, ankle or shoulder replacement or spinal surgery.',l:['About the package','pricing.html#joint-replacement-package']},
    {k:['triage','free','consultation','not sure','advice'],a:'You can have a free 15-minute triage call with one of our physiotherapists before you book, with no obligation.',l:['Book a free triage call','contact.html?triage=1#enquiry-form']},
    {k:['step','plan','process','how does it work','first visit','assessment'],a:'Our 3-step plan: 1) a comprehensive assessment at home, 2) a review of your case by our specialist team, 3) a personalised treatment plan delivered at home.',l:['Your 3-step plan','your-3-step-plan.html']},
    {k:['insurance','insurer','allianz','cigna','freedom','bupa','axa','vitality'],a:'We work with major private health insurers, including Allianz, Freedom Health Insurance and Cigna. Cover varies, so contact us to check your policy before your appointment.'},
    {k:['area','where','cover','location','postcode','near','travel'],a:'We visit patients at home in the areas shown on the map on our Contact page. If you can’t see your area, call us on '+PHONE+' and we’ll check.',l:['See the areas we cover','contact.html']},
    {k:['weekend','evening','when','available','availability','wait','waiting','soon','appointment time','hours'],a:'We offer weekday, evening and weekend appointments, and we have no waiting lists.'},
    {k:['book','booking','appointment','arrange','visit'],a:'You can book by phone on '+PHONE+', by email, or with the quick enquiry tab here. We’ll arrange a time that suits you.',l:['Book online','contact.html']},
    {k:['qualified','registered','hcpc','csp','experience','who','physio','therapist','team'],a:'Our physiotherapists are HCPC and CSP registered, with extensive NHS and private healthcare experience.',l:['Meet our physios','physios.html']},
    {k:['guarantee','not happy','unhappy','satisfied','change physio','different physio'],a:'If you or your family are not satisfied after your initial assessment, we will arrange a different physiotherapist for you.',l:['Our guarantee','satisfaction-guarantee.html']},
    {k:['neuro','stroke','parkinson','ms ','multiple sclerosis','brain'],a:'Yes, we provide neurological physiotherapy at home, for example after a stroke or for Parkinson’s or MS.',l:['Neurological physiotherapy','neurological-physiotherapy.html']},
    {k:['sport','running','football','gym','sprain','ligament'],a:'We treat sports injuries at home, from sprains and strains to ligament injuries and getting you back to sport.',l:['Sports injury rehab','sports-injury-rehabilitation.html']},
    {k:['back','neck','shoulder','joint','muscle','pain','arthritis'],a:'We assess and treat joint and muscle pain at home, including back, neck and shoulder pain and arthritis.',l:['Joint & muscle pain','joint-muscle-pain.html']},
    {k:['fall','balance','walking','mobility','elderly','older'],a:'We help with falls prevention, balance and walking, so you can stay safe and independent at home.',l:['Falls & balance','falls-prevention-balance.html']},
    {k:['care home','nursing home','resident'],a:'Yes, we visit care homes and provide physiotherapy for residents.',l:['Care home physiotherapy','care-home-physiotherapy.html']},
    {k:['work','workplace','occupational','employer','office'],a:'We offer occupational health physiotherapy, and can see you at your workplace.',l:['Occupational health','occupational-health-physiotherapy.html']},
    {k:['child','children','kid','baby','teen'],a:'We offer home visits for all ages, including children.',l:['Home visits for all ages','home-visits-all-ages.html']},
    {k:['phone','call','number','email','contact','whatsapp','speak','talk'],a:'Call us on '+PHONE+' or email '+EMAIL+'. You can also send a quick enquiry from the tab above.'}
  ];
  var CHIPS=['Prices','Orthopaedic package','Free triage call','Areas we cover','Insurance','Book a visit'];
  function answer(q){
    var t=' '+q.toLowerCase()+' ',best=null,score=0;
    KB.forEach(function(e){var s=0;e.k.forEach(function(k){if(t.indexOf(k)>-1)s+=k.length>4?2:1});if(s>score){score=s;best=e}});
    return best||{a:'Sorry, I’m not sure about that one. Our team will be happy to help: call '+PHONE+', or send us a quick enquiry and we’ll get back to you.',enq:true};
  }

  var root=el('div','hh');root.id='hcp-help';
  var fab=el('button','hh-fab');fab.type='button';fab.setAttribute('aria-expanded','false');fab.setAttribute('aria-controls','hh-panel');
  fab.innerHTML=I.chat+'<span>Chat &amp; enquiries</span>';
  var panel=el('div','hh-panel');panel.id='hh-panel';panel.hidden=true;panel.setAttribute('role','dialog');panel.setAttribute('aria-label','Chat and quick enquiry');
  var head=el('div','hh-head');var ht=el('div','hh-ht');ht.appendChild(el('b',null,'Home Care Physio'));ht.appendChild(el('small',null,'Ask a question or send a quick enquiry'));
  var close=el('button','hh-x');close.type='button';close.setAttribute('aria-label','Close');close.innerHTML=I.x;head.appendChild(ht);head.appendChild(close);
  var tabs=el('div','hh-tabs');tabs.setAttribute('role','tablist');
  var tChat=el('button',null,'Ask a question'),tEnq=el('button',null,'Quick enquiry');
  [tChat,tEnq].forEach(function(b){b.type='button';b.setAttribute('role','tab');tabs.appendChild(b)});
  // chat pane
  var pChat=el('div','hh-pane hh-chat');var log=el('div','hh-log');log.setAttribute('aria-live','polite');
  var chips=el('div','hh-chips');CHIPS.forEach(function(c){var b=el('button',null,c);b.type='button';b.addEventListener('click',function(){ask(c)});chips.appendChild(b)});
  var cf=el('form','hh-ask');var ci=el('input');ci.type='text';ci.placeholder='Type your question…';ci.setAttribute('aria-label','Your question');ci.maxLength=300;
  var cs=el('button','btn green','Send');cs.type='submit';cf.appendChild(ci);cf.appendChild(cs);
  pChat.appendChild(log);pChat.appendChild(chips);pChat.appendChild(cf);
  pChat.appendChild(el('p','hh-note','Automated assistant with general information only, not medical advice. In an emergency call 999.'));
  // enquiry pane
  var pEnq=el('form','hh-pane hh-enq');pEnq.noValidate=true;
  function field(lbl,tag,type){var w=el('label','hh-f');w.appendChild(el('span',null,lbl));var i=el(tag);if(type)i.type=type;w.appendChild(i);pEnq.appendChild(w);return i}
  var fN=field('Your name','input','text'),fP=field('Phone (optional)','input','tel'),fM=field('How can we help?','textarea');fM.rows=3;fN.autocomplete='name';fP.autocomplete='tel';
  var err=el('p','hh-err');err.hidden=true;pEnq.appendChild(err);
  var acts=el('div','hh-acts');
  var bWa=el('button','hh-wa');bWa.type='button';bWa.innerHTML=I.wa+'<span>Send by WhatsApp</span>';
  var bEm=el('button','hh-em');bEm.type='button';bEm.innerHTML=I.mail+'<span>Send by email</span>';
  if(WA)acts.appendChild(bWa);acts.appendChild(bEm);pEnq.appendChild(acts);
  var alt=el('p','hh-note');alt.appendChild(document.createTextNode('Or call us on '));var al=el('a',null,PHONE);al.href='tel:'+TEL;alt.appendChild(al);pEnq.appendChild(alt);
  panel.appendChild(head);panel.appendChild(tabs);panel.appendChild(pChat);panel.appendChild(pEnq);
  root.appendChild(panel);root.appendChild(fab);document.body.appendChild(root);

  function bubble(who,text,link,enq){var b=el('div','hh-msg '+who);b.appendChild(el('p',null,text));
    if(link){var a=el('a','hh-link',link[0]+' \u2192');a.href=url(link[1]);b.appendChild(a)}
    if(enq){var e=el('button','hh-link','Send a quick enquiry \u2192');e.type='button';e.addEventListener('click',function(){tab(1);fM.value=lastQ;fN.focus()});b.appendChild(e)}
    log.appendChild(b);log.scrollTop=log.scrollHeight}
  var lastQ='';
  function ask(q){q=q.trim();if(!q)return;lastQ=q;bubble('me',q);var r=answer(q);setTimeout(function(){bubble('bot',r.a,r.l,r.enq)},250)}
  cf.addEventListener('submit',function(e){e.preventDefault();ask(ci.value);ci.value=''});
  bubble('bot','Hi! I can answer common questions about our home physiotherapy, prices and booking. What would you like to know?');
  function tab(i){[tChat,tEnq].forEach(function(b,k){b.setAttribute('aria-selected',k===i?'true':'false');b.classList.toggle('on',k===i)});pChat.hidden=i!==0;pEnq.hidden=i!==1}
  tChat.addEventListener('click',function(){tab(0)});tEnq.addEventListener('click',function(){tab(1)});tab(0);
  function msg(){var n=fN.value.trim(),m=fM.value.trim();
    if(!n||!m){err.textContent='Please add your name and a short message.';err.hidden=false;return null}err.hidden=true;
    return 'Hello Home Care Physio, this is '+n+(fP.value.trim()?' ('+fP.value.trim()+')':'')+'.\n\n'+m}
  bWa.addEventListener('click',function(){var t=msg();if(t)window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(t),'_blank','noopener')});
  bEm.addEventListener('click',function(){var t=msg();if(t)location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent('Website enquiry from '+fN.value.trim())+'&body='+encodeURIComponent(t)});
  function open(o){panel.hidden=!o;root.classList.toggle('open',o);fab.setAttribute('aria-expanded',o?'true':'false');if(o)(pChat.hidden?fN:ci).focus();else fab.focus()}
  fab.addEventListener('click',function(){open(panel.hidden)});close.addEventListener('click',function(){open(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!panel.hidden)open(false)});
  [].slice.call(document.querySelectorAll('[data-open-chat]')).forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();tab(0);open(panel.hidden)})});
  var mwa=document.querySelector('.mbar-wa');if(mwa&&WA){mwa.href='https://wa.me/'+WA;mwa.target='_blank';mwa.rel='noopener';mwa.hidden=false}
  [].slice.call(document.querySelectorAll('[data-open-enquiry]')).forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();tab(1);open(true)})});
})();
