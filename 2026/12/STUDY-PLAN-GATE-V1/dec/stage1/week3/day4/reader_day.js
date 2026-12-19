/* ================= Week 3 Day 4 reader (inserted into the review page script by build_reader.py) =================
   Replaces pick(), restoreIn(), gradeMulti(), gradeNat(), fill(), paint(), openCalc() and closeCalc() of the review
   page, and adds: per-topic evaluation with an unanswered list and full wrong-answer cards, topic-level progress,
   smooth scrolling and "done -> next", draggable / resizable pins, the GATE virtual calculator, interactive graphs. */

/* ---------- evaluate each topic ---------- */
function lastTopic(unit){var ts=$$('.tunit',unit);return ts.length?ts[ts.length-1]:null;}
function scopeOf(w){var tu=w.closest('.tunit');if(tu)return tu;var u=w.closest('.unit');return u?lastTopic(u):null;}
function topicKey(tu){var u=tu.closest('.unit');return 'ev-'+u.dataset.s+'-t'+tu.dataset.t;}
function evaluatedT(tu){var r=tu&&S.q[topicKey(tu)];return !!(r&&r.c==='ev');}
function hasKey(w){return !!(w.dataset.key||w.dataset.nat);}
function topicQs(tu){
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
  var qs=topicQs(tu),ev=evaluatedT(tu);
  tu.classList.toggle('evald',ev||!qs.length);
  if(!qs.length)return;
  var isGate=!!$('details[data-sol]',tu);
  var bar=$('.evalbar',inn);
  if(!bar){bar=document.createElement('div');bar.className='evalbar';
    var nx=$('.nexttopic',inn);
    if(isGate){inn.insertBefore(bar,inn.firstChild);}else if(nx)inn.insertBefore(bar,nx);else inn.appendChild(bar);}
  var left=qs.filter(function(w){return !answerOf(w);}),ans=qs.length-left.length;
  var isPrac=!!$('.wg.prac',tu);
  var what=isGate?'your answer to the GATE question at the top of this section':ans+' of '+qs.length+(isPrac?' practice questions':' checks')+' answered in this topic';
  if(!ev){
    bar.innerHTML='<div class="evh">'+(isGate?'Evaluate the GATE question':isPrac?'Evaluate the practice questions':'Evaluate this topic')+'</div><p>'+
      (isGate?(ans?'Your answer is saved: ':'Not answered yet: ')+what+'.':what+'. The answers'+(isPrac?' and worked solutions':'')+' open after you evaluate.')+'</p>'+
      '<button type="button" class="btn primary" data-evalt="'+topicKey(tu)+'">'+(isGate?'Evaluate my GATE answer':isPrac?'Evaluate practice':'Evaluate topic')+'</button>'+
      (left.length?'<div class="unans"><div class="ua-h">'+(left.length===1?'1 question not answered yet':left.length+' questions not answered yet')+'</div>'+
        left.map(function(w){return '<button type="button" class="ua" data-gotoq="'+w.id+'"><b>'+esc(label(w).replace(/^GATE question · /,'GATE · ').split(' · paper')[0])+'</b><span>'+esc(stemPreview(w))+'</span><i>Go to ▴</i></button>';}).join('')+'</div>':'');
  }else{
    var ok=qs.filter(function(w){return isRight(w,answerOf(w));}).length;
    var bad=qs.filter(function(w){return !isRight(w,answerOf(w));});
    bar.innerHTML='<div class="evh">'+(isGate?'GATE question':isPrac?'Practice score':'Topic score')+'</div><p class="evscore"><b>'+ok+' / '+qs.length+'</b> correct'+
      (left.length?' · '+left.length+' not answered':'')+'</p>'+
      '<button type="button" class="btn" data-reevalt="'+topicKey(tu)+'">Clear my answers and try again</button>'+
      (bad.length?'<div class="wronglist"><div class="wl-h">'+(bad.length===1?'1 question to look at again':bad.length+' questions to look at again')+'</div>'+
        bad.map(wrongCard).join('')+'</div>':'');
    schedule(bar);
  }
}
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

/* ---------- interactive graphs ---------- */
var GRAPHS={
  cubic:{fns:{'x³ − 3x':{f:function(x){return x*x*x-3*x;},d:function(x){return 3*x*x-3;},dd:function(x){return 6*x;},xr:[-2.6,2.6],yr:[-4.5,4.5],x0:1.6,snap:[-1,1]}}},
  convex:{fns:{'eˣ':{f:Math.exp,d:Math.exp,dd:Math.exp,xr:[-4,2],yr:[-1.5,6],x0:0.5},
               'x²':{f:function(x){return x*x;},d:function(x){return 2*x;},dd:function(){return 2;},xr:[-2.5,2.5],yr:[-1.5,5],x0:1.2,snap:[0]},
               'eˣ + x²':{f:function(x){return Math.exp(x)+x*x;},d:function(x){return Math.exp(x)+2*x;},dd:function(x){return Math.exp(x)+2;},xr:[-2.5,1.6],yr:[-1,6],x0:0.6,snap:[-0.3517]},
               'x⁴':{f:function(x){return x*x*x*x;},d:function(x){return 4*x*x*x;},dd:function(x){return 12*x*x;},xr:[-1.6,1.6],yr:[-1,5],x0:0.9,snap:[0]}}},
  dice:{discrete:true,n:[1,100],n0:10}
};
function cssv(n){return getComputedStyle(document.documentElement).getPropertyValue(n).trim()||'#888';}
function fmt4(v){return Math.abs(v)<5e-5?'0':(+v.toFixed(4)).toString();}
function initGraphs(root){
  $$('.igraph',root).forEach(function(g){
    if(g.dataset.ok)return;g.dataset.ok='1';
    var spec=GRAPHS[g.dataset.g];if(!spec)return;
    var sel=$('.ig-sel',g),ctl=$('.ig-ctl',g);
    if(spec.discrete){
      ctl.innerHTML='<label for="">n</label><input type="range" min="'+spec.n[0]+'" max="'+spec.n[1]+'" step="1" value="'+spec.n0+'" aria-label="number of dice">';
      g._st={n:spec.n0};
    }else{
      var names=Object.keys(spec.fns);
      if(names.length>1)sel.innerHTML=names.map(function(n,i){return '<button type="button" data-fn="'+n+'" class="'+(i?'':'on')+'">f = '+n+'</button>';}).join('');
      g._st={fn:names[0],x:spec.fns[names[0]].x0};
      ctl.innerHTML='<label>x</label><input type="range" step="0.01" aria-label="x">'+'<span class="ig-snaps"></span>';
      graphSetFn(g,names[0]);
    }
    var inp=$('input[type=range]',ctl);
    inp.addEventListener('input',function(){if(spec.discrete)g._st.n=+inp.value;else g._st.x=+inp.value;drawGraph(g);});
    g.addEventListener('click',function(e){var b=e.target.closest('[data-fn]');if(b){$$('[data-fn]',g).forEach(function(x){x.classList.toggle('on',x===b);});graphSetFn(g,b.dataset.fn);drawGraph(g);}
      var s=e.target.closest('[data-snap]');if(s){g._st.x=+s.dataset.snap;inp.value=g._st.x;drawGraph(g);}});
    var cv=$('canvas',g),drag=false;
    function setX(e){var r=cv.getBoundingClientRect(),fx=(e.clientX-r.left)/r.width;
      if(spec.discrete){g._st.n=Math.max(spec.n[0],Math.min(spec.n[1],Math.round(spec.n[0]+fx*(spec.n[1]-spec.n[0]))));inp.value=g._st.n;}
      else{var F=spec.fns[g._st.fn];g._st.x=Math.max(F.xr[0],Math.min(F.xr[1],F.xr[0]+fx*(F.xr[1]-F.xr[0])));inp.value=g._st.x;}
      drawGraph(g);}
    cv.addEventListener('pointerdown',function(e){drag=true;setX(e);});
    cv.addEventListener('pointermove',function(e){if(drag)setX(e);});
    ['pointerup','pointerleave','pointercancel'].forEach(function(ev){cv.addEventListener(ev,function(){drag=false;});});
    if(window.ResizeObserver)new ResizeObserver(function(){drawGraph(g);}).observe(cv);
    drawGraph(g);
  });
}
function graphSetFn(g,name){
  var F=GRAPHS[g.dataset.g].fns[name];g._st.fn=name;g._st.x=F.x0;
  var inp=$('.ig-ctl input',g);inp.min=F.xr[0];inp.max=F.xr[1];inp.value=F.x0;
  $('.ig-snaps',g).innerHTML=(F.snap||[]).map(function(s){return '<button type="button" data-snap="'+s+'">x = '+fmt4(s)+'</button>';}).join('');
}
function redrawGraphs(root){$$('.igraph',root).forEach(drawGraph);}
function drawGraph(g){
  var spec=GRAPHS[g.dataset.g],cv=$('canvas',g);if(!spec||!cv)return;
  var W=cv.clientWidth,H=cv.clientHeight;if(!W||!H)return;
  var dpr=window.devicePixelRatio||1;cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);
  var c=cv.getContext('2d');c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,W,H);
  var ink=cssv('--ink'),dim=cssv('--faint'),teal=cssv('--teal'),coral=cssv('--coral'),must=cssv('--mustard'),navy='rgb('+cssv('--blue-rgb')+')';
  var pad={l:34,r:10,t:10,b:22};c.font='11px '+(cssv('--f-m')||'monospace');c.lineWidth=1;
  var rd=$('.ig-read',g);
  if(spec.discrete){
    var n0=spec.n[0],n1=spec.n[1],X=function(n){return pad.l+(n-n0)/(n1-n0)*(W-pad.l-pad.r);},Y=function(p){return H-pad.b-p*(H-pad.t-pad.b);};
    c.strokeStyle=dim;c.fillStyle=dim;c.beginPath();c.moveTo(pad.l,Y(0));c.lineTo(W-pad.r,Y(0));c.moveTo(pad.l,Y(0));c.lineTo(pad.l,Y(1));c.stroke();
    [0,0.5,1].forEach(function(p){c.fillText(String(p),4,Y(p)+4);c.setLineDash([3,3]);c.beginPath();c.moveTo(pad.l,Y(p));c.lineTo(W-pad.r,Y(p));c.stroke();c.setLineDash([]);});
    [1,25,50,75,100].forEach(function(n,i,a){c.textAlign=i===0?'left':i===a.length-1?'right':'center';c.fillText(String(n),i===a.length-1?W-pad.r:X(n),H-6);});c.textAlign='left';
    c.strokeStyle=teal;c.lineWidth=2.2;c.beginPath();
    for(var n=n0;n<=n1;n++){var p=1-Math.pow(5/6,n);if(n===n0)c.moveTo(X(n),Y(p));else c.lineTo(X(n),Y(p));}c.stroke();
    c.strokeStyle=must;c.lineWidth=2;c.beginPath();for(n=n0;n<=n1;n++){var q=Math.pow(5/6,n);if(n===n0)c.moveTo(X(n),Y(q));else c.lineTo(X(n),Y(q));}c.stroke();
    var nn=g._st.n,pa=1-Math.pow(5/6,nn),pn=Math.pow(5/6,nn);
    c.strokeStyle=coral;c.lineWidth=1.2;c.beginPath();c.moveTo(X(nn),Y(0));c.lineTo(X(nn),Y(1));c.stroke();
    c.fillStyle=coral;c.beginPath();c.arc(X(nn),Y(pa),4.5,0,7);c.fill();
    c.fillStyle=teal;c.fillText('P(at least one 1)',W-pad.r-118,Y(0.9));c.fillStyle=must;c.fillText('P(no 1) = (5/6)ⁿ',W-pad.r-112,Y(0.12));
    rd.innerHTML='n = <b>'+nn+'</b> dice · P(no 1) = (5/6)<sup>'+nn+'</sup> = <b>'+(pn<1e-4?pn.toExponential(3):pn.toFixed(4))+'</b><br>'+
      'P(at least one 1) = 1 − (5/6)<sup>'+nn+'</sup> = <b>'+(pa>0.9999?pa.toFixed(10):pa.toFixed(4))+'</b>'+(pa<1?' · <em>still less than 1</em>':'');
    return;
  }
  var F=spec.fns[g._st.fn],x0=g._st.x;
  var X=function(x){return pad.l+(x-F.xr[0])/(F.xr[1]-F.xr[0])*(W-pad.l-pad.r);},Y=function(y){return H-pad.b-(y-F.yr[0])/(F.yr[1]-F.yr[0])*(H-pad.t-pad.b);};
  c.save();c.beginPath();c.rect(pad.l,pad.t,W-pad.l-pad.r,H-pad.t-pad.b);c.clip();
  c.strokeStyle=dim;c.lineWidth=1;c.beginPath();c.moveTo(pad.l,Y(0));c.lineTo(W-pad.r,Y(0));c.moveTo(X(0),pad.t);c.lineTo(X(0),H-pad.b);c.stroke();
  c.strokeStyle=teal;c.lineWidth=2.4;c.beginPath();
  for(var i=0;i<=240;i++){var x=F.xr[0]+i/240*(F.xr[1]-F.xr[0]),y=F.f(x);if(i===0)c.moveTo(X(x),Y(y));else c.lineTo(X(x),Y(y));}c.stroke();
  var y0=F.f(x0),m=F.d(x0);
  c.strokeStyle=coral;c.lineWidth=1.6;c.beginPath();c.moveTo(X(F.xr[0]),Y(y0+m*(F.xr[0]-x0)));c.lineTo(X(F.xr[1]),Y(y0+m*(F.xr[1]-x0)));c.stroke();
  c.fillStyle=navy;c.beginPath();c.arc(X(x0),Y(y0),5,0,7);c.fill();
  c.restore();
  c.fillStyle=dim;
  [F.xr[0],0,F.xr[1]].forEach(function(t,i){c.textAlign=i===0?'left':i===2?'right':'center';c.fillText(fmt4(t),i===2?W-pad.r:X(t),H-6);});c.textAlign='left';
  [F.yr[0],F.yr[1]].forEach(function(t){c.fillText(fmt4(t),2,Y(t)+4);});
  var d2=F.dd(x0),flat=Math.abs(m)<0.02;
  var verdict=flat?(d2>0.02?'f′ = 0 and f″ > 0: <b>local minimum</b> here':d2<-0.02?'f′ = 0 and f″ < 0: <b>local maximum</b> here':'f′ = 0 and f″ = 0: <em>the test fails</em>'):
    (m<0?'f′ < 0: the graph is falling here':'f′ > 0: the graph is rising here');
  var extra='';
  if(g.dataset.g==='convex')extra=g._st.fn==='eˣ'?'<br>f′ = eˣ is never 0: <em>no minimum</em>, although f″ > 0 everywhere.':
    g._st.fn==='x⁴'?'<br>Strictly convex, but f″(0) = 0: f″ > 0 is enough, not needed.':'<br>The coral tangent stays below the whole curve.';
  if(g.dataset.g==='cubic')extra='<br>At x = 1 the minimum is local: f(1) = −2, but f(−2.5) = '+fmt4(F.f(-2.5))+' is lower.';
  rd.innerHTML='x = <b>'+fmt4(x0)+'</b> · f(x) = <b>'+fmt4(y0)+'</b> · f′(x) = <b>'+fmt4(m)+'</b> · f″(x) = <b>'+fmt4(d2)+'</b><br>'+verdict+extra;
}
new MutationObserver(function(){redrawGraphs(document);}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
if(window.matchMedia)window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change',function(){redrawGraphs(document);});

if($('#calcbtn'))$('#calcbtn').onclick=function(){var f=$('#gcalc');if(f&&f.classList.contains('show'))closeCalc();else openCalc(null);};
