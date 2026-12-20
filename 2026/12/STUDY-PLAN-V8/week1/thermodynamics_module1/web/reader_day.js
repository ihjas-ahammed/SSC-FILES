/* ================= Thermodynamics Module 1 reader (inserted into the review page script by build_reader.py) =================
   From the GATE Week 3 Day 4 reader: per-topic evaluation with an unanswered list and full wrong-answer cards,
   topic-level progress, smooth scrolling and "done -> next", draggable / resizable pins, the virtual calculator.
   Added for this book: free-response practice. Each practice problem is asked as written with an answer box; the
   Evaluate button at the end of Practice first opens self-check MCQs under every problem (stage 1), and evaluating
   those grades them and opens the model answers (stage 2). The graphs of Day 4 are not used. */

/* ---------- evaluate each topic ---------- */
function lastTopic(unit){var ts=$$('.tunit',unit);return ts.length?ts[ts.length-1]:null;}
function scopeOf(w){var tu=w.closest('.tunit');if(tu)return tu;var u=w.closest('.unit');return u?lastTopic(u):null;}
function topicKey(tu){var u=tu.closest('.unit');return 'ev-'+u.dataset.s+'-t'+tu.dataset.t;}
function evaluatedT(tu){var r=tu&&S.q[topicKey(tu)];return !!(r&&r.c==='ev');}
function hasKey(w){return !!(w.dataset.key||w.dataset.nat);}
function frKey(tu){var u=tu.closest('.unit');return 'fr-'+u.dataset.s+'-t'+tu.dataset.t;}
function isFr(tu){return !!(tu&&$('.frp',tu));}
function frShown(tu){var r=S.q[frKey(tu)];return !!(r&&r.c==='shown');}
function topicQs(tu){
  if(isFr(tu)&&!frShown(tu))return [];
  var qs=$$('.wg.q',tu).filter(hasKey);
  var u=tu.closest('.unit');
  if(u&&tu===lastTopic(u))qs=$$('.lead .wg.q',u).filter(hasKey).concat(qs);
  return qs;
}
function answerOf(w){var r=S.q[w.id];return r&&r.c?String(r.c):'';}
function isRight(w,c){
  if(w.dataset.nat){var got=num(c);if(!isFinite(got))return false;
    if(w.dataset.lo!=null&&w.dataset.lo!==''){return got>=+w.dataset.lo-1e-9&&got<=+w.dataset.hi+1e-9;}
    var key=num(w.dataset.nat);return Math.abs(got-key)<=Math.max(1e-9,Math.abs(key)*0.005+0.0051);}
  return c.split('').sort().join('')===keyOf(w).split('').sort().join('');
}
function savedMsg(w){return 'Answer saved. It is checked when you evaluate'+(w.classList.contains('exam')?' your GATE answer.':' this topic.');}
function pick(opt){
  var w=opt.closest('.wg');if(!w)return;
  var tu=scopeOf(w);if(tu&&evaluatedT(tu))return;
  var box=opt.closest('.opts');
  if(box.classList.contains('multi'))opt.classList.toggle('sel');
  else $$('.opt',box).forEach(function(o){o.classList.toggle('sel',o===opt);});
  var c=$$('.opt.sel',box).map(function(o){return o.dataset.o;}).join('');
  S.q[w.id]={c:c};save();
  msg(w,c?savedMsg(w)+(box.classList.contains('multi')?' MSQ: choose every right option.':''):'','saved');
  if(tu)evalBar(tu);
}
function gradeMulti(w){}
function gradeNat(w){var inp=$('.nat input',w);if(inp)natSave(w,inp.value);}
function natSave(w,v){
  var tu=scopeOf(w);if(tu&&evaluatedT(tu))return;
  S.q[w.id]={c:String(v||'').trim()};save();
  msg(w,String(v||'').trim()?savedMsg(w):'','saved');
  if(tu)evalBar(tu);
}
document.addEventListener('input',function(e){if(e.target.matches('.wg.q .nat input')){natSave(e.target.closest('.wg'),e.target.value);}});
function natKeyText(w){return w.dataset.lo&&w.dataset.lo!==w.dataset.hi?w.dataset.lo+' to '+w.dataset.hi:w.dataset.nat;}
function showNat(w,c){
  var inp=$('.nat input',w),ok=isRight(w,c);
  if(inp){inp.value=c;inp.disabled=true;inp.classList.toggle('ok',ok);inp.classList.toggle('no',!ok);}
  w.classList.add('marked');
  msg(w,ok?'✓ Correct':(c?'✗ Not quite. The answer is '+natKeyText(w)+'.':'✗ Not answered. The answer is '+natKeyText(w)+'.'),ok?'good':'badc');
  score(w,ok);openReveal(w);
}
function restoreIn(root){
  $$('.wg.q',root).forEach(function(w){
    var c=answerOf(w),tu=scopeOf(w),ev=tu&&evaluatedT(tu)&&hasKey(w);
    w.classList.remove('marked');
    $$('.opt',w).forEach(function(o){o.classList.remove('sel','right','wrong','miss');});
    var inp=$('.nat input',w);if(inp){inp.disabled=false;inp.classList.remove('ok','no');inp.value=c;}
    var qm=$('.qmsg',w);if(qm){qm.textContent='';qm.className='qmsg';}
    var sc=$('.wh .sc',w);if(sc){sc.textContent='';sc.className='sc';}
    if(ev){
      if(w.dataset.nat){showNat(w,c);return;}
      grade(w,c?c.split(''):[],true);
      if(!c)msg(w,'✗ Not answered. The answer is '+keyOf(w).split('').map(function(x){return '('+x+')';}).join(' and ')+'.','badc');
      return;
    }
    if(c){$$('.opt',w).forEach(function(o){o.classList.toggle('sel',c.indexOf(o.dataset.o)>=0);});msg(w,savedMsg(w),'saved');}
  });
  $$('.trynew',root).forEach(paintSelf);
  frRestore(root);
  var tus=root.classList&&root.classList.contains('tunit')?[root]:$$('.tunit',root);
  tus.forEach(evalBar);
  var u=root.closest&&root.closest('.unit');if(u)syncExam(u);
}
function syncExam(u){var t=lastTopic(u);u.classList.toggle('exev',!!(t&&evaluatedT(t)));}
function stemPreview(w){var p=$('.wb>p',w);return p?p.textContent.replace(/\s+/g,' ').trim().slice(0,80):'';}
function wrongCard(w){
  var c=answerOf(w),key=w.dataset.nat||keyOf(w),wb=$('.wb',w),stem=[];
  [].forEach.call(wb.children,function(n){
    if(n.matches('.opts,.qmsg,details,.nat,.btn,button,[data-tosol]'))return;
    stem.push(n.outerHTML);});
  var body='';
  if(w.dataset.nat){
    body='<div class="wnat"><span class="you"><b>Yours</b>'+(c?esc(c):'<i>not answered</i>')+'</span><span class="key"><b>Answer</b>'+esc(natKeyText(w))+'</span></div>';
  }else{
    body='<div class="wopts">'+$$('.opt',w).map(function(o){var v=o.dataset.o,isK=key.indexOf(v)>=0,isC=c.indexOf(v)>=0,ot=$('.ot',o);
      return '<div class="wo'+(isK?' k':'')+(isC?' c':'')+'"><span class="bub">'+esc(v.toUpperCase())+'</span><span class="ot">'+(ot?ot.innerHTML:'')+'</span>'+
        '<span class="wtag">'+(isK&&isC?'yours · right':isK?'right answer':isC?'your choice':'')+'</span></div>';}).join('')+'</div>'+
      (c?'':'<div class="wblank">Not answered</div>');
  }
  var expl='';
  if(w.classList.contains('exam')){var u=w.closest('.unit'),s=u&&$('details[data-sol] .rb',u);if(s)expl=s.innerHTML;}
  else{var d=$('details.reveal .rb',w);if(d)expl=d.innerHTML;}
  return '<div class="wrong"><div class="wl-lab">'+esc(label(w))+'</div><div class="wq">'+stem.join('')+'</div>'+body+
    (expl?'<div class="wsol"><div class="wl-lab">'+(w.classList.contains('check')&&!w.classList.contains('prac')?'Answer':'Worked solution')+'</div>'+expl+'</div>':'')+'</div>';
}
function evalBar(tu){
  if(!tu)return;var inn=$('.tbody>.in',tu);if(!inn)return;
  var qs=topicQs(tu),ev=evaluatedT(tu),fr=isFr(tu);
  tu.classList.toggle('evald',ev||(!qs.length&&!fr));
  if(fr){tu.classList.toggle('frshown',frShown(tu));tu.classList.toggle('frevald',frShown(tu)&&ev);}
  if(fr&&!frShown(tu)){frBar(tu,inn);return;}
  if(!qs.length)return;
  var isGate=!!$('details[data-sol]',tu);
  var bar=$('.evalbar',inn);
  if(!bar){bar=document.createElement('div');bar.className='evalbar';
    var nx=$('.nexttopic',inn);
    if(isGate){inn.insertBefore(bar,inn.firstChild);}else if(nx)inn.insertBefore(bar,nx);else inn.appendChild(bar);}
  var left=qs.filter(function(w){return !answerOf(w);}),ans=qs.length-left.length;
  var isPrac=fr;
  var what=isGate?'your answer to the GATE question at the top of this section':ans+' of '+qs.length+(isPrac?' self-check questions':' checks')+' answered in this topic';
  if(!ev){
    bar.innerHTML='<div class="evh">'+(isGate?'Evaluate the GATE question':isPrac?'Check your practice answers':'Evaluate this topic')+'</div><p>'+
      (isGate?(ans?'Your answer is saved: ':'Not answered yet: ')+what+'.':what+'. The answers'+(isPrac?' and the model answers':'')+' open after you evaluate.')+'</p>'+
      '<button type="button" class="btn primary" data-evalt="'+topicKey(tu)+'">'+(isGate?'Evaluate my GATE answer':isPrac?'Evaluate self-checks':'Evaluate topic')+'</button>'+
      (left.length?'<div class="unans"><div class="ua-h">'+(left.length===1?'1 question not answered yet':left.length+' questions not answered yet')+'</div>'+
        left.map(function(w){return '<button type="button" class="ua" data-gotoq="'+w.id+'"><b>'+esc(label(w).replace(/^GATE question · /,'GATE · ').split(' · paper')[0])+'</b><span>'+esc(stemPreview(w))+'</span><i>Go to ▴</i></button>';}).join('')+'</div>':'');
  }else{
    var ok=qs.filter(function(w){return isRight(w,answerOf(w));}).length;
    var bad=qs.filter(function(w){return !isRight(w,answerOf(w));});
    bar.innerHTML='<div class="evh">'+(isGate?'GATE question':isPrac?'Practice self-check score':'Topic score')+'</div><p class="evscore"><b>'+ok+' / '+qs.length+'</b> correct'+
      (left.length?' · '+left.length+' not answered':'')+'</p>'+
      '<button type="button" class="btn" data-reevalt="'+topicKey(tu)+'">Clear my answers and try again</button>'+
      (bad.length?'<div class="wronglist"><div class="wl-h">'+(bad.length===1?'1 question to look at again':bad.length+' questions to look at again')+'</div>'+
        bad.map(wrongCard).join('')+'</div>':'');
    schedule(bar);
  }
}
function frBar(tu,inn){
  var bar=$('.evalbar',inn);
  if(!bar){bar=document.createElement('div');bar.className='evalbar';var nx=$('.nexttopic',inn);if(nx)inn.insertBefore(bar,nx);else inn.appendChild(bar);}
  var ps=$$('.frp',tu),wrote=ps.filter(function(p){var t=$('textarea',p);return t&&t.value.trim();}).length;
  bar.innerHTML='<div class="evh">Evaluate practice</div><p>'+wrote+' of '+ps.length+' answers written here. '+
    'Solve every problem first, in the boxes or on paper. Evaluate opens short self-check questions under each problem; '+
    'the model answers open after you check those.</p>'+
    '<button type="button" class="btn primary" data-frshow="'+frKey(tu)+'">Evaluate</button>';
}
function frTopic(k){var m=k.match(/^fr-(.+)-t(\d+)$/);if(!m)return null;var u=document.getElementById(m[1]);return u?$('.tunit[data-t="'+m[2]+'"]',u):null;}
function frShow(k){
  var tu=frTopic(k);if(!tu)return;
  S.q[k]={c:'shown',t:Date.now()};save(true);
  var u=tu.closest('.unit');restoreIn($('.ubody>.in',u));paint();
  schedule(tu);
  setTimeout(function(){var f=$('.frp .frq',tu);if(f)scrollTo_(f.closest('.frp'));},40);
}
var frT={};
document.addEventListener('input',function(e){
  var t=e.target;if(!t.matches||!t.matches('textarea[data-fra]'))return;
  var id='fra-'+t.dataset.fra;clearTimeout(frT[id]);
  frT[id]=setTimeout(function(){S.q[id]={c:t.value};save();var tu=t.closest('.tunit');if(tu&&!frShown(tu))frBar(tu,$('.tbody>.in',tu));},400);
});
function frRestore(root){$$('textarea[data-fra]',root).forEach(function(t){var r=S.q['fra-'+t.dataset.fra];if(r&&typeof r.c==='string'&&document.activeElement!==t)t.value=r.c;});}
function topicByKey(k){var m=k.match(/^(?:ev|td)-(.+)-t(\d+)$/);if(!m)return null;var u=document.getElementById(m[1]);return u?$('.tunit[data-t="'+m[2]+'"]',u):null;}
function evaluateTopic(k,btn){
  var tu=topicByKey(k);if(!tu)return;var qs=topicQs(tu);
  var left=qs.filter(function(w){return !answerOf(w);}).length;
  if(left&&!btn.dataset.sure){btn.dataset.sure='1';btn.textContent='Evaluate anyway';
    var p=document.createElement('p');p.className='evwarn';p.textContent=left+(left===1?' question is':' questions are')+' not answered yet.';
    btn.parentNode.insertBefore(p,btn);return;}
  qs.forEach(function(w){var c=answerOf(w);S.q[w.id]={c:c,ok:isRight(w,c)?1:0};S.lab[w.id]=label(w);});
  S.q[k]={c:'ev',t:Date.now()};
  save(true);var u=tu.closest('.unit');restoreIn($('.ubody>.in',u));paint();
  setTimeout(function(){var b=$('.evalbar',tu);if(b)scrollTo_(b);},40);
}
function retryTopic(k,btn){
  if(!btn.dataset.sure){btn.dataset.sure='1';btn.textContent='Tap again to clear this topic';return;}
  var tu=topicByKey(k);if(!tu)return;
  topicQs(tu).forEach(function(w){S.q[w.id]={c:''};delete S.lab[w.id];});
  S.q[k]={c:''};
  save(true);var u=tu.closest('.unit');restoreIn($('.ubody>.in',u));paint();
}
function flash(el){el.classList.add('pressing');setTimeout(function(){el.classList.remove('pressing');},1400);}
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-evalt]');if(b){evaluateTopic(b.dataset.evalt,b);return;}
  var fs=e.target.closest('[data-frshow]');if(fs){frShow(fs.dataset.frshow);return;}
  var r=e.target.closest('[data-reevalt]');if(r){retryTopic(r.dataset.reevalt,r);return;}
  var g=e.target.closest('[data-gotoq]');if(g){var q=document.getElementById(g.dataset.gotoq);if(q){var tu=q.closest('.tunit');
    if(tu&&!tu.classList.contains('open')){tu.classList.add('open');syncOpenUI(tu);}scrollTo_(q);flash(q);}return;}
});

/* ---------- topic-level progress ---------- */
var TOPICS=null;
function topicCounts(){
  if(!TOPICS){TOPICS={};Object.keys(SEC).forEach(function(id){TOPICS[id]=((BOOK.secs[id]||'').match(/class="tunit/g)||[]).length||1;});}
  return TOPICS;}
function topicDone(sid,t){
  if(doneMap()[sid])return true;
  var e=S.q['ev-'+sid+'-t'+t],d=S.q['td-'+sid+'-t'+t];return !!((e&&e.c==='ev')||(d&&d.c==='done'));}
function paint(){
  var dm=doneMap(),tc=topicCounts(),tot=0,dn=0;
  Object.keys(SEC).forEach(function(id){for(var t=0;t<tc[id];t++){tot++;if(topicDone(id,t))dn++;}});
  var pct=tot?Math.round(100*dn/tot):0;
  $('#ringp').setAttribute('stroke-dashoffset',String(88-88*(tot?dn/tot:0)));$('#ringpct').textContent=pct+'%';
  var doneLbl=S.paperless?'✓ Completed (Paper-less)':'✓ Completed',todoLbl=S.paperless?'Mark as completed (Paper-less)':'Mark as completed';
  $$('[data-tick]').forEach(function(b){var on=!!dm[b.dataset.tick];
    if(b.classList.contains('tick'))b.classList.toggle('on',on);
    else{b.classList.toggle('completed',on);b.textContent=on?doneLbl:todoLbl;}});
  $$('.unit').forEach(function(u){var id=u.dataset.s,n=tc[id]||1,all=true;
    var segs=$('.uh .segs',u);if(!segs){segs=document.createElement('span');segs.className='segs';segs.setAttribute('aria-hidden','true');
      segs.innerHTML=new Array(n+1).join('<i></i>');var h3=$('.uh h3',u);if(h3)h3.appendChild(segs);}
    $$('i',segs).forEach(function(s,t){var on=topicDone(id,t);s.classList.toggle('on',on);if(!on)all=false;});
    u.classList.toggle('done',!!dm[id]||all);});
  var bar=$('#tsegs');if(!bar){bar=document.createElement('div');bar.id='tsegs';bar.setAttribute('aria-label','Topics done');
    bar.innerHTML=Object.keys(SEC).map(function(id){return '<span class="sg" data-sg="'+id+'">'+new Array((tc[id]||1)+1).join('<i></i>')+'</span>';}).join('');
    $('#top').appendChild(bar);}
  $$('.sg',bar).forEach(function(g){var id=g.dataset.sg;$$('i',g).forEach(function(s,t){s.classList.toggle('on',topicDone(id,t));});});
  bar.title=dn+' of '+tot+' topics done';
  $$('[data-star]').forEach(function(b){var on=!!S.star[b.dataset.star];b.classList.toggle('on',on);
    if(b.classList.contains('star'))b.textContent=on?'★':'☆';else b.textContent=on?'★ Starred':'☆ Star';});
  BOOK.parts.forEach(function(p,pi){var c=$('[data-pc="'+pi+'"]');if(!c||!p.secs.length)return;
    var d=0,n=0;p.secs.forEach(function(s){for(var t=0;t<(tc[s.id]||1);t++){n++;if(topicDone(s.id,t))d++;}});c.textContent=d+'/'+n+' topics';});
  var nb=savedCount(),badge=$('#nav .badge');badge.hidden=!nb;badge.textContent=nb;
}

/* ---------- smooth scrolling, one section and one topic open, done -> next ---------- */
function topOff(){return document.getElementById('top').offsetHeight+6;}
function smoothTo(el){
  requestAnimationFrame(function(){requestAnimationFrame(function(){
    var y=el.getBoundingClientRect().top+window.pageYOffset-topOff();
    window.scrollTo({top:Math.max(0,y),behavior:'smooth'});});});
}
function openTopic(tu){
  var u=tu.closest('.unit');
  $$('.tunit.open',u).forEach(function(o){if(o!==tu)o.classList.remove('open');});
  tu.classList.add('open');syncOpenUI(tu);redrawGraphs(tu);smoothTo(tu);
}
function nextSectionId(id){var ks=Object.keys(SEC),i=ks.indexOf(id);return i>=0&&i+1<ks.length?ks[i+1]:null;}
function goNextSection(id){
  var u=document.getElementById(id);if(u)toggle(u,false);
  var nx=nextSectionId(id);if(!nx){if(u)smoothTo(u);return;}
  var mod=$('#part-'+SEC[nx].part);toggle(mod,true);
  var nu=document.getElementById(nx);toggle(nu,true);setLast(nx);smoothTo(nu);
}
document.addEventListener('click',function(e){
  if(e.target.closest('#pins,#gcalc,.igraph'))return;
  var th=e.target.closest('.th');
  if(th){var tu=th.parentNode;if(tu.classList.contains('open')){openTopic(tu);}return;}
  var nt=e.target.closest('[data-next]');
  if(nt){var cur=nt.closest('.tunit'),u=cur&&cur.closest('.unit');
    if(u){S.q['td-'+u.dataset.s+'-t'+cur.dataset.t]={c:'done',t:Date.now()};save(true);paint();
      var op=$('.tunit.open',u);if(op){redrawGraphs(op);smoothTo(op);}}
    return;}
  var tick=e.target.closest('[data-tick]');
  if(tick){var id=tick.dataset.tick;if(doneMap()[id])setTimeout(function(){goNextSection(id);},60);return;}
  var uh=e.target.closest('.uh');
  if(uh&&!e.target.closest('.star,.tick')){var u2=uh.parentNode;if(u2.classList.contains('open')){
      $$('.unit.open').forEach(function(o){if(o!==u2)toggle(o,false);});smoothTo(u2);}}
});

/* ---------- open a section: as the review's fill(), plus the graphs ---------- */
function fill(unit){
  var inn=$('.ubody>.in',unit);
  if(inn.dataset.ok)return;
  var id=unit.dataset.s,nextId=nextSectionId(id);
  var bar='<div class="donebar"><button type="button" class="btn markdone" data-tick="'+id+'">Mark section done</button>'+
    '<button type="button" class="btn bm" data-star="'+id+'">☆ Star</button><span class="grow"></span>'+
    (nextId?'<button type="button" class="btn primary" data-goto="'+nextId+'">Next section</button>':'')+'</div>';
  inn.innerHTML=BOOK.secs[id]+bar;
  inn.dataset.ok='1';
  unit.classList.toggle('leaf',!$('.tunit',inn));
  restoreIn(inn);
  if(S.rv)$$('details.reveal',inn).forEach(function(d){d.open=true;});
  if(S.tp)$$('.tunit',inn).forEach(function(t){t.classList.add('open');});
  ensureVisibleTopic(unit);
  schedule(inn);
  initGraphs(inn);
  paint();
}

/* ---------- long-press to pin; drag and resize the pins ---------- */
var PIN_SEL='.fig:not(.pending),.cue .cimg,.tblwrap,.dm,.pin-me';
var pressT=null,pressEl=null,pressX=0,pressY=0,pressFired=false;
function pinnable(t){if(!t||t.closest('#pins,.pin,#gcalc,#lb,.card3d,.igraph'))return null;return t.closest(PIN_SEL);}
function fitPin(p){
  /* fit the content to the pin in both directions: never a scroll bar; a resized pin may also zoom up (to 3x) */
  var z=$('.pinz',p),b=$('.pinb',p);if(!z||!b)return;
  z.style.zoom='';
  var W=b.clientWidth-2,H=b.clientHeight-2,nw=z.scrollWidth,nh=z.scrollHeight;
  if(!W||!H||!nw||!nh)return;
  var s=Math.min(W/nw,H/nh);
  s=p.classList.contains('sized')?Math.min(3,s):Math.min(1,s);
  s=Math.max(.3,s);
  if(Math.abs(s-1)>.02)z.style.zoom=String(s);
}
function pinIt(el){
  var box=$('#pins');if(!box){box=document.createElement('div');box.id='pins';document.body.appendChild(box);}
  var c=el.cloneNode(true);c.removeAttribute('id');c.classList.remove('pressing');
  $$('img[data-i]',c).forEach(function(im){var d=BOOK.imgs[im.dataset.i];if(d)im.src=d;});
  $$('[id]',c).forEach(function(n){n.removeAttribute('id');});
  var kind=el.matches('.tblwrap')?'table':el.matches('.dm')?'equation':'figure';
  var p=document.createElement('div');p.className='pin';
  p.innerHTML='<div class="pinh" data-pindrag><span>pinned '+kind+'</span><button type="button" data-pinfit aria-label="Fit to content">⤢</button>'+
    '<button type="button" data-pinx aria-label="Remove pin">✕</button></div><div class="pinb"><div class="pinz"></div></div>'+
    '<span class="pingrip" data-pingrip aria-label="Resize"></span>';
  $('.pinz',p).appendChild(c);
  box.insertBefore(p,box.firstChild);
  var all=$$('.pin');while(all.length>3){all[all.length-1].remove();all=$$('.pin');}
  $$('img',p).forEach(function(im){if(!im.complete)im.addEventListener('load',function(){fitPin(p);},{once:true});});
  fitPin(p);
  toast('Pinned. Drag its bar to move it, its corner to resize, ✕ to remove.');
}
function freePin(p){
  if(p.classList.contains('free'))return;
  var r=p.getBoundingClientRect();
  p.style.width=r.width+'px';p.style.left=r.left+'px';p.style.top=r.top+'px';
  p.classList.add('free');document.body.appendChild(p);
}
var pinDrag=null;
document.addEventListener('pointerdown',function(e){
  var grip=e.target.closest('[data-pingrip]'),bar=e.target.closest('[data-pindrag]');
  if(!(grip||bar)||e.target.closest('button'))return;
  var p=(grip||bar).closest('.pin');freePin(p);
  var r=p.getBoundingClientRect();
  pinDrag={p:p,mode:grip?'size':'move',x:e.clientX,y:e.clientY,l:r.left,t:r.top,w:r.width,h:r.height,id:e.pointerId};
  try{(grip||bar).setPointerCapture(e.pointerId);}catch(_){}
  e.preventDefault();
});
document.addEventListener('pointermove',function(e){
  if(!pinDrag||e.pointerId!==pinDrag.id)return;
  var d=pinDrag,dx=e.clientX-d.x,dy=e.clientY-d.y,vw=window.innerWidth,vh=window.innerHeight;
  if(d.mode==='move'){
    d.p.style.left=Math.min(vw-40,Math.max(-d.w+60,d.l+dx))+'px';
    d.p.style.top=Math.min(vh-30,Math.max(0,d.t+dy))+'px';
  }else{
    d.p.classList.add('sized');
    d.p.style.width=Math.max(140,Math.min(vw-4,d.w+dx))+'px';
    d.p.style.height=Math.max(90,Math.min(vh-8,d.h+dy))+'px';
    d.p.style.maxHeight='none';
    fitPin(d.p);
  }
});
['pointerup','pointercancel'].forEach(function(ev){document.addEventListener(ev,function(e){if(pinDrag&&e.pointerId===pinDrag.id)pinDrag=null;});});
function pressEnd(){clearTimeout(pressT);pressT=null;if(pressEl)pressEl.classList.remove('pressing');pressEl=null;}
document.addEventListener('pointerdown',function(e){
  if(e.button&&e.button!==0)return;var el=pinnable(e.target);if(!el)return;
  pressEl=el;pressX=e.clientX;pressY=e.clientY;pressFired=false;
  setTimeout(function(){if(pressEl===el&&pressT)el.classList.add('pressing');},170);
  pressT=setTimeout(function(){pressFired=true;var x=pressEl;pressEnd();if(x)pinIt(x);if(navigator.vibrate)navigator.vibrate(18);},520);
},{passive:true});
document.addEventListener('pointermove',function(e){if(pressT&&(Math.abs(e.clientX-pressX)>9||Math.abs(e.clientY-pressY)>9))pressEnd();},{passive:true});
['pointerup','pointercancel','scroll'].forEach(function(ev){document.addEventListener(ev,function(){if(pressT)pressEnd();},{passive:true,capture:true});});
document.addEventListener('contextmenu',function(e){var el=pinnable(e.target);if(!el)return;e.preventDefault();
  if(!pressFired){pressEnd();pinIt(el);}pressFired=false;});
document.addEventListener('click',function(e){
  if(pressFired&&pinnable(e.target)){e.preventDefault();e.stopPropagation();pressFired=false;return;}
  var x=e.target.closest('[data-pinx]');if(x){x.closest('.pin').remove();return;}
  var f=e.target.closest('[data-pinfit]');if(f){var p=f.closest('.pin');p.classList.remove('sized');p.style.width='';p.style.height='';p.style.maxHeight='';
    if(p.classList.contains('free')){p.style.width='max-content';}fitPin(p);return;}
},true);
window.addEventListener('resize',function(){$$('.pin').forEach(fitPin);});

/* ---------- the GATE virtual scientific calculator (TCS iON layout) ---------- */
var GC={tok:[],entry:'',val:null,repr:'',deg:true,mem:0,ans:0,done:false,err:'',target:null};
var GC_UN={
  sin:['sin',function(v){return trig(Math.sin,v);}],cos:['cos',function(v){return trig(Math.cos,v);}],tan:['tan',function(v){
    if(GC.deg&&Math.abs(((v%180)+180)%180-90)<1e-12)throw 0;return trig(Math.tan,v);}],
  asin:['sin⁻¹',function(v){return atrig(Math.asin,v);}],acos:['cos⁻¹',function(v){return atrig(Math.acos,v);}],atan:['tan⁻¹',function(v){return atrig(Math.atan,v);}],
  sinh:['sinh',Math.sinh],cosh:['cosh',Math.cosh],tanh:['tanh',Math.tanh],asinh:['sinh⁻¹',Math.asinh],acosh:['cosh⁻¹',Math.acosh],atanh:['tanh⁻¹',Math.atanh],
  log2:['log₂',Math.log2],ln:['ln',Math.log],log:['log',Math.log10],exp:['e^',Math.exp],p10:['10^',function(v){return Math.pow(10,v);}],
  sq:['sqr',function(v){return v*v;}],cube:['cube',function(v){return v*v*v;}],sqrt:['√',Math.sqrt],cbrt:['∛',Math.cbrt],
  inv:['1/',function(v){return 1/v;}],abs:['abs',Math.abs],fact:['fact',function(v){if(v<0||v>170||Math.abs(v-Math.round(v))>1e-9)throw 0;var r=1;for(var k=2;k<=Math.round(v);k++)r*=k;return r;}],
  pct:['%',function(v){return v/100;}]
};
var GC_BIN={add:['+',1],sub:['−',1],mul:['×',2],div:['÷',2],mod:[' mod ',2],pow:['^',3],yroot:[' yroot ',3],logy:[' log base ',3],ee:['e',4]};
function trig(f,v){var r=f(GC.deg?v*Math.PI/180:v);return Math.abs(r)<1e-12?0:r;}
function atrig(f,v){var r=f(v);if(isNaN(r))throw 0;return GC.deg?r*180/Math.PI:r;}
function gcFmt(v){
  if(typeof v!=='number'||!isFinite(v)||isNaN(v))return 'Math Error';
  if(v===0)return '0';var a=Math.abs(v);
  if(a>=1e15||a<1e-9)return v.toExponential(10).replace(/\.?0+e/,'e').replace('e+','e+').replace(/e/,'e');
  return String(+v.toPrecision(14));
}
function gcOperand(){
  if(GC.entry!==''&&GC.entry!=='-'){return {v:parseFloat(GC.entry),r:GC.entry};}
  if(GC.val!=null)return {v:GC.val,r:GC.repr};
  return null;
}
function gcGroupBack(){ /* a closed bracket at the end becomes one operand */
  var t=GC.tok;if(!t.length||t[t.length-1].t!==')')return null;
  var depth=0;for(var i=t.length-1;i>=0;i--){if(t[i].t===')')depth++;else if(t[i].t==='('){depth--;if(depth===0)break;}}
  if(i<0)return null;var part=t.slice(i);var v=gcEvalTokens(part.slice(1,-1));
  var r='('+gcRepr(part.slice(1,-1))+')';GC.tok=t.slice(0,i);return {v:v,r:r};
}
function gcRepr(tok){return tok.map(function(x){return x.t==='n'?x.r:x.t==='o'?GC_BIN[x.o][0]:x.t;}).join('');}
function gcEvalTokens(tok){
  var out=[],ops=[];
  function apply(){var o=ops.pop(),b=out.pop(),a=out.pop();if(a===undefined||b===undefined)throw 0;
    var r;switch(o){case 'add':r=a+b;break;case 'sub':r=a-b;break;case 'mul':r=a*b;break;case 'div':if(b===0)throw 0;r=a/b;break;
      case 'mod':if(b===0)throw 0;r=a%b;break;case 'pow':r=Math.pow(a,b);break;
      case 'yroot':if(b===0)throw 0;r=(a<0&&Math.abs(b%2)===1)?-Math.pow(-a,1/b):Math.pow(a,1/b);break;
      case 'logy':r=Math.log(a)/Math.log(b);break;case 'ee':r=a*Math.pow(10,b);break;}
    if(typeof r!=='number'||isNaN(r)||!isFinite(r))throw 0;out.push(r);}
  tok.forEach(function(x){
    if(x.t==='n')out.push(x.v);
    else if(x.t==='(')ops.push('(');
    else if(x.t===')'){while(ops.length&&ops[ops.length-1]!=='(')apply();ops.pop();}
    else{var p=GC_BIN[x.o][1];while(ops.length&&ops[ops.length-1]!=='('&&(GC_BIN[ops[ops.length-1]][1]>p||(GC_BIN[ops[ops.length-1]][1]===p&&x.o!=='pow')))apply();ops.push(x.o);}
  });
  while(ops.length){if(ops[ops.length-1]==='('){ops.pop();continue;}apply();}
  if(out.length!==1)throw 0;return out[0];
}
function gcFresh(){if(GC.done){GC.tok=[];GC.done=false;}GC.err='';}
function gcPress(k){
  try{gcKey(k);}catch(_){GC.err='Math Error';GC.tok=[];GC.entry='';GC.val=null;GC.repr='';GC.done=true;}
  gcPaint();
}
function gcKey(k){
  if(/^d[0-9]$/.test(k)||k==='dot'){
    var ch=k==='dot'?'.':k.slice(1);
    if(GC.done){GC.tok=[];GC.done=false;}GC.err='';
    if(GC.val!=null&&GC.entry===''){GC.val=null;GC.repr='';}
    if(ch==='.'&&GC.entry.indexOf('.')>=0)return;
    if(GC.entry.replace('-','').length>=15)return;
    GC.entry=(GC.entry===''||GC.entry==='0')&&ch!=='.'?ch:(GC.entry===''&&ch==='.'?'0.':(GC.entry==='-0'&&ch!=='.'?'-'+ch:GC.entry+ch));
    return;}
  if(k==='C'){GC.tok=[];GC.entry='';GC.val=null;GC.repr='';GC.done=false;GC.err='';return;}
  if(k==='back'){if(GC.entry!==''&&!GC.done){GC.entry=GC.entry.slice(0,-1);if(GC.entry==='-')GC.entry='';}return;}
  if(k==='deg'||k==='rad'){GC.deg=k==='deg';return;}
  if(k==='MC'){GC.mem=0;return;}
  if(k==='MS'||k==='Mp'||k==='Mm'){var cv=gcShown();if(cv==null)return;GC.mem=k==='MS'?cv:k==='Mp'?GC.mem+cv:GC.mem-cv;return;}
  if(k==='MR'||k==='pi'||k==='e'){
    if(GC.done){GC.tok=[];GC.done=false;}
    GC.entry='';GC.val=k==='MR'?GC.mem:k==='pi'?Math.PI:Math.E;GC.repr=k==='MR'?gcFmt(GC.mem):k==='pi'?'π':'e';return;}
  if(k==='neg'){
    if(GC.entry!==''){GC.entry=GC.entry.charAt(0)==='-'?GC.entry.slice(1):'-'+GC.entry;return;}
    if(GC.done){GC.tok=[];GC.done=false;GC.val=GC.ans;GC.repr=gcFmt(GC.ans);}
    if(GC.val!=null){GC.val=-GC.val;GC.repr='negate('+GC.repr+')';return;}
    GC.entry='-';return;}
  if(GC_UN[k]){
    var op;
    if(GC.done){GC.tok=[];GC.done=false;op={v:GC.ans,r:gcFmt(GC.ans)};}
    else op=gcOperand()||gcGroupBack();
    if(!op)return;
    var f=GC_UN[k],v=f[1](op.v);if(typeof v!=='number'||isNaN(v)||!isFinite(v))throw 0;
    GC.val=v;GC.repr=(k==='inv'?'1/('+op.r+')':k==='pct'?op.r+'%':f[0]+'('+op.r+')');GC.entry='';return;}
  if(GC_BIN[k]){
    if(GC.done){GC.tok=[{t:'n',v:GC.ans,r:gcFmt(GC.ans)}];GC.done=false;GC.entry='';GC.val=null;}
    else{var o2=gcOperand();
      if(o2){GC.tok.push({t:'n',v:o2.v,r:o2.r});GC.entry='';GC.val=null;GC.repr='';}
      else{var last=GC.tok[GC.tok.length-1];
        if(!last){if(k!=='sub')return;GC.entry='-';return;}
        if(last.t==='o'){last.o=k;return;}
        if(last.t==='('){if(k==='sub'){GC.entry='-';}return;}}}
    GC.tok.push({t:'o',o:k});return;}
  if(k==='lp'){gcFresh();var o3=gcOperand();if(o3){GC.tok.push({t:'n',v:o3.v,r:o3.r});GC.tok.push({t:'o',o:'mul'});GC.entry='';GC.val=null;GC.repr='';}
    GC.tok.push({t:'('});return;}
  if(k==='rp'){var open=GC.tok.filter(function(x){return x.t==='(';}).length-GC.tok.filter(function(x){return x.t===')';}).length;
    if(open<=0)return;var o4=gcOperand();if(o4){GC.tok.push({t:'n',v:o4.v,r:o4.r});GC.entry='';GC.val=null;GC.repr='';}
    if(GC.tok.length&&GC.tok[GC.tok.length-1].t==='o')throw 0;
    GC.tok.push({t:')'});return;}
  if(k==='eq'){
    if(GC.done)return;
    var o5=gcOperand();if(o5){GC.tok.push({t:'n',v:o5.v,r:o5.r});}
    else if(GC.tok.length&&GC.tok[GC.tok.length-1].t==='o')throw 0;
    var opn=GC.tok.filter(function(x){return x.t==='(';}).length-GC.tok.filter(function(x){return x.t===')';}).length;
    while(opn-->0)GC.tok.push({t:')'});
    if(!GC.tok.length)return;
    var res=gcEvalTokens(GC.tok);GC.ans=res;GC.entry='';GC.val=null;GC.repr='';GC.done=true;return;}
}
function gcShown(){if(GC.done)return GC.ans;var o=gcOperand();return o?o.v:null;}
function gcPaint(){
  var f=$('#gcalc');if(!f)return;
  var ex=gcRepr(GC.tok)+(GC.done?' =':'')+(!GC.done&&GC.val!=null?GC.repr:'');
  $('#gc-expr').innerHTML='<bdi>'+esc(ex||' ')+'</bdi>';
  var shown=GC.err?GC.err:GC.done?gcFmt(GC.ans):GC.entry!==''?GC.entry:GC.val!=null?gcFmt(GC.val):'0';
  $('#gc-val').textContent=shown;
  $('#gc-m').classList.toggle('on',GC.mem!==0);
  $('#gc-deg').classList.toggle('on',GC.deg);$('#gc-rad').classList.toggle('on',!GC.deg);
  f.classList.toggle('target',!!(GC.target&&document.body.contains(GC.target)&&GC.done&&!GC.err));
}
function gcBuild(){
  if($('#gcalc'))return;
  var K=function(id,lab,cls){return '<button type="button" class="k'+(cls?' '+cls:'')+'" data-gk="'+id+'">'+lab+'</button>';};
  var fn=[['sinh','sinh'],['cosh','cosh'],['tanh','tanh'],['ee','Exp'],['lp','('],['rp',')'],
          ['asinh','sinh<sup>-1</sup>'],['acosh','cosh<sup>-1</sup>'],['atanh','tanh<sup>-1</sup>'],['log2','log<sub>2</sub>x'],['ln','ln'],['log','log'],
          ['pi','π'],['e','e'],['fact','n!'],['logy','log<sub>y</sub>x'],['exp','e<sup>x</sup>'],['p10','10<sup>x</sup>'],
          ['sin','sin'],['cos','cos'],['tan','tan'],['pow','x<sup>y</sup>'],['cube','x<sup>3</sup>'],['sq','x<sup>2</sup>'],
          ['asin','sin<sup>-1</sup>'],['acos','cos<sup>-1</sup>'],['atan','tan<sup>-1</sup>'],['yroot','<sup>y</sup>√x'],['cbrt','<sup>3</sup>√x'],['abs','|x|']];
  var nm=[['back','←','red w2'],['C','C','red'],['neg','+/-'],['sqrt','√'],
          ['d7','7'],['d8','8'],['d9','9'],['div','/'],['pct','%'],
          ['d4','4'],['d5','5'],['d6','6'],['mul','*'],['inv','1/x'],
          ['d1','1'],['d2','2'],['d3','3'],['sub','-'],['eq','=','eq'],
          ['d0','0','w2'],['dot','.'],['add','+']];
  var h='<div class="gc-title" data-gcdrag><b>Scientific Calculator</b><button type="button" class="gc-use" id="gc-use">Use in answer</button>'+
    '<button type="button" id="gc-x" aria-label="Close calculator">✕</button></div><div class="gc-body">'+
    '<div class="gc-disp" aria-live="polite"><div class="gc-expr" id="gc-expr"></div><div class="gc-val" id="gc-val">0</div></div>'+
    '<div class="gc-row1">'+K('mod','mod')+'<button type="button" class="gc-radio on" id="gc-deg" data-gk="deg"><i></i>Deg</button>'+
    '<button type="button" class="gc-radio" id="gc-rad" data-gk="rad"><i></i>Rad</button><span class="gc-m" id="gc-m">M</span>'+
    K('MC','MC')+K('MR','MR')+K('MS','MS')+K('Mp','M+')+K('Mm','M-')+'</div>'+
    '<div class="gc-keys"><div class="gc-fn">'+fn.map(function(k){return K(k[0],k[1]);}).join('')+'</div>'+
    '<div class="gc-num">'+nm.map(function(k){return K(k[0],k[1],k[2]);}).join('')+'</div></div>'+
    '<div class="gc-hint">As in the GATE exam: type the number, then a one-number key (<b>30 sin</b>). Two-number keys take the second number after them: '+
    '<b>2 x<sup>y</sup> 10 =</b>, <b>8 <sup>y</sup>√x 3 =</b>, <b>8 log<sub>y</sub>x 2 =</b>, <b>7 mod 3 =</b>, <b>1.5 Exp 3 =</b>. ← deletes a digit, C clears all. The exam calculator takes clicks only.</div></div>';
  var f=document.createElement('div');f.id='gcalc';f.setAttribute('role','dialog');f.setAttribute('aria-label','Scientific calculator');f.innerHTML=h;
  document.body.appendChild(f);
  f.addEventListener('pointerdown',function(e){var b=e.target.closest('button');if(b)e.preventDefault();});
  f.addEventListener('click',function(e){
    var b=e.target.closest('[data-gk]');if(b){gcPress(b.dataset.gk);return;}
    if(e.target.closest('#gc-x')){closeCalc();return;}
    if(e.target.closest('#gc-use')){if(GC.target&&GC.done){GC.target.value=gcFmt(GC.ans);
      GC.target.dispatchEvent(new Event('input',{bubbles:true}));toast('Put into your answer');}return;}
  });
  var dr=null,t=$('.gc-title',f);
  t.addEventListener('pointerdown',function(e){if(e.target.closest('button')||window.innerWidth<=640)return;var r=f.getBoundingClientRect();
    dr={x:e.clientX,y:e.clientY,l:r.left,t:r.top,id:e.pointerId};try{t.setPointerCapture(e.pointerId);}catch(_){}});
  t.addEventListener('pointermove',function(e){if(!dr||e.pointerId!==dr.id)return;
    f.style.right='auto';f.style.bottom='auto';
    f.style.left=Math.max(0,Math.min(window.innerWidth-80,dr.l+e.clientX-dr.x))+'px';
    f.style.top=Math.max(0,Math.min(window.innerHeight-40,dr.t+e.clientY-dr.y))+'px';});
  ['pointerup','pointercancel'].forEach(function(ev){t.addEventListener(ev,function(){dr=null;});});
}
function openCalc(target){
  gcBuild();GC.target=target||null;
  if(document.activeElement&&document.activeElement.blur)document.activeElement.blur();
  $('#gcalc').classList.add('show');if($('#calcbtn'))$('#calcbtn').classList.add('on');gcPaint();
}
function closeCalc(){var f=$('#gcalc');if(f)f.classList.remove('show');if($('#calcbtn'))$('#calcbtn').classList.remove('on');}
document.addEventListener('keydown',function(e){
  var f=$('#gcalc');if(!f||!f.classList.contains('show'))return;
  if(e.target.matches&&e.target.matches('input,textarea'))return;
  var m={'Enter':'eq','=':'eq','Backspace':'back','Delete':'C','+':'add','-':'sub','*':'mul','/':'div','.':'dot','(':'lp',')':'rp','^':'pow','%':'pct'};
  var id=/^[0-9]$/.test(e.key)?'d'+e.key:m[e.key];
  if(id){e.preventDefault();gcPress(id);}
});

/* ---------- no interactive graphs in this book ---------- */
function initGraphs(){}
function redrawGraphs(){}

if($('#calcbtn'))$('#calcbtn').onclick=function(){var f=$('#gcalc');if(f&&f.classList.contains('show'))closeCalc();else openCalc(null);};
