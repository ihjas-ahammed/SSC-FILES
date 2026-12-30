/* ================= Week 5 Day 6 reader (inserted into the review page script by build_reader.py) =================
   Replaces pick(), restoreIn(), gradeMulti(), gradeNat(), fill(), paint(), openCalc() and closeCalc() of the review
   page, and adds: per-topic evaluation with an unanswered list and full wrong-answer cards, topic-level progress,
   smooth scrolling and "done -> next", titled pins (floating, or docked in the side view), the GATE virtual
   calculator, graphs with only a legend, list answers for NAT, the column switch and side view, Createday / Review
   notes (device + cloud), the phone notes strip, and the study timer with its day view in Settings.
   Day 2: twin questions after a wrong answer, terms that go to the notes, the place of a note, sorting, progress
   against time with a forecast, wrapping pins, and Python boxes that can be edited and reset.
   Day 3: a log of every graded answer, formulas in notes with a live preview, notes at full width with one line of
   small tools, a coloured code editor, and one study timer for all devices.
   From Week 5 Day 1: a number field calculates when the text starts with "=", the page does not scroll past an answer without a dot, dots are fixed after
   the final evaluation, notes under a box draw their maths and grow with the text, SQL boxes run in the page, graphs may stand in a Just look box.
   Week 5 Day 5: the tables of an SQL box can be changed, and new tables can be made.
      A practice problem that is wrong on the first try shows a hint and no answer; three confidence dots on every question, green locks the answer; a note
   box under the GATE question, each practice problem and each See it / Just look / Rules card box. */

/* ---------- confidence dots, second try, notes under a box ---------- */
function confOf(w){var r=S.q['cf-'+w.id];return r&&r.c?r.c:'';}
function locked(w){return confOf(w)==='g';}
function isFinal(w){if(isTwin(w))return twinGraded(w);var tu=scopeOf(w);return !!(tu&&evaluatedT(tu)&&!waiting(w));}
function waiting(w){var r=S.q[w.id];return !!(r&&r.w);}
function rightNow(w){return !waiting(w)&&isRight(w,answerOf(w));}
function paintConf(w){
  var h=$('.wh',w);if(!h)return;var c=$('.conf',h);
  if(!c){c=document.createElement('span');c.className='conf';c.setAttribute('role','group');c.setAttribute('aria-label','How sure are you');
    c.innerHTML=[['r','Not sure'],['y','Half sure'],['g','Sure: lock my answer']].map(function(x){
      return '<button type="button" data-conf="'+x[0]+'" title="'+x[1]+'" aria-label="'+x[1]+'"><i></i></button>';}).join('');
    h.insertBefore(c,$('.sc',h));}
  var v=confOf(w);$$('button',c).forEach(function(b){b.classList.toggle('on',b.dataset.conf===v);b.setAttribute('aria-pressed',b.dataset.conf===v?'true':'false');});
  w.classList.toggle('locked',v==='g');var fin=isFinal(w);c.classList.toggle('fixed',fin);c.classList.remove('ask');$$('button',c).forEach(function(b){b.disabled=fin;});
  var inp=$('.nat input',w);if(inp&&v==='g')inp.disabled=true;}
function phint(w){var n=w.nextElementSibling;if(n&&n.classList.contains('phint'))return n;return $('.phint',w);}
function paintAgain(w){
  var wait=waiting(w),h=phint(w),bar=$('.again',w);
  w.classList.toggle('waiting',wait);
  if(h){if(h.parentNode!==$('.wb',w))$('.wb',w).appendChild(h);h.hidden=!wait;}
  if(!wait){if(bar)bar.remove();return;}
  if(!bar){bar=document.createElement('div');bar.className='again';bar.innerHTML='<button type="button" class="btn primary" data-again="1">Check again</button>';$('.wb',w).insertBefore(bar,$('.wb>.unote',w));}
  msg(w,(answerOf(w)?'✗ Not yet. ':'✗ Not answered. ')+'Read the hint and try once more. The answer stays closed.','badc');}
function unoteId(el){
  if(el.classList.contains('wg'))return 'u-'+el.id;
  var u=el.closest('.unit');return 'u-'+u.dataset.s+'-b'+$$('.note',u).indexOf(el);}
function addNoteBoxes(root){
  $$('.wg.exam,.wg.prac,.note.see,.note.look,.note.card',root).forEach(function(el){
    if(el.classList.contains('twin')||el.closest('.wronglist'))return;
    var box=$('.unote',el),id=unoteId(el),n=NOTES[id],text=n&&!n.del?n.text:'';
    if(!box){box=document.createElement('div');box.className='unote';box.dataset.u=id;
      box.innerHTML='<button type="button" data-unote="1">✎ Note</button>';(el.classList.contains('wg')?$('.wb',el):el).appendChild(box);}
    var ta=$('textarea',box);
    if(!ta&&text)ta=unoteField(box);
    if(ta&&ta!==document.activeElement)ta.value=text;if(ta){preview(ta);growTa(ta);}});}
function unoteField(box){var ta=document.createElement('textarea');ta.setAttribute('aria-label','Note for the review');ta.placeholder='A note for the review';box.appendChild(ta);$('button',box).hidden=true;return ta;}
/* the field is as high as its text; it never scrolls inside */
function growTa(ta){if(!ta.offsetParent)return;var y=window.pageYOffset;ta.style.height='auto';ta.style.height=(ta.scrollHeight+2)+'px';if(window.pageYOffset!==y)window.scrollTo(0,y);}
window.addEventListener('resize',function(){$$('.unote textarea').forEach(growTa);});
document.addEventListener('input',function(e){
  var box=e.target.closest&&e.target.closest('.unote');if(!box)return;
  preview(e.target);growTa(e.target);
  var id=box.dataset.u,text=e.target.value,n=NOTES[id],el=box.closest('.wg,.note'),u=el.closest('.unit'),tu=el.closest('.tunit');
  if(!n){if(!text.trim())return;
    var at=el.matches('.wg')?label(el).replace(/ \/ \d+/,''):txt($('.nh',el));
    n=NOTES[id]={id:id,tag:'review',sid:u.dataset.s,sec:secName(u.dataset.s),topic:tu?txt($('.th h4',tu)):'',
      pos:{t:tu?+tu.dataset.t:0,at:shortT(at,60),f:0,y:Math.round(window.pageYOffset)},day:'__DAYLABEL__',t:Date.now()};}
  n.text=text;n.del=text.trim()?0:1;n.u=Date.now();saveNotesLocal();pushNote(id);paintNotes();});
document.addEventListener('click',function(e){
  var add=e.target.closest('[data-unote]');if(add){unoteField(add.closest('.unote')).focus();return;}
  var cf=e.target.closest('[data-conf]');if(cf){var w=cf.closest('.wg'),v=cf.dataset.conf;
    if(isFinal(w))return;                                             /* graded: the dot is part of the record */
    if(locked(w)){toast('Green: this answer is locked');return;}
    if(v==='g'&&!answerOf(w)){toast('Choose your answer first, then green');return;}
    S.q['cf-'+w.id]={c:confOf(w)===v?'':v};save(true);paintConf(w);return;}
  var ag=e.target.closest('[data-again]');if(ag){var q=ag.closest('.wg'),c=answerOf(q);
    if(!c){msg(q,q.dataset.nat?'Type your answer first.':'Choose an answer first.','badc');return;}
    var hint=listHint(q,c);if(hint){msg(q,hint,'badc');return;}
    S.q[q.id]={c:c,ok:isRight(q,c)?1:0,n:2};S.lab[q.id]=label(q);logAttempts([q]);save(true);
    restoreIn($('.ubody>.in',q.closest('.unit')));paint();return;}
});

/* ---------- a number field that calculates like a cell of a table program: "=" starts a formula ---------- */
var FX={
  SUM:function(a){return a.reduce(function(x,y){return x+y;},0);},PRODUCT:function(a){return a.reduce(function(x,y){return x*y;},1);},
  AVERAGE:function(a){return FX.SUM(a)/need(a,1,1e9);},MAX:function(a){need(a,1,1e9);return Math.max.apply(0,a);},MIN:function(a){need(a,1,1e9);return Math.min.apply(0,a);},
  COUNT:function(a){return a.length;},ABS:function(a){need(a,1);return Math.abs(a[0]);},SQRT:function(a){need(a,1);return Math.sqrt(a[0]);},
  POWER:function(a){need(a,2);return Math.pow(a[0],a[1]);},EXP:function(a){need(a,1);return Math.exp(a[0]);},LN:function(a){need(a,1);return Math.log(a[0]);},
  LOG10:function(a){need(a,1);return FX.LOG([a[0],10]);},LOG2:function(a){need(a,1);return FX.LOG([a[0],2]);},
  LOG:function(a){need(a,1,2);var b=a.length>1?a[1]:10,v=Math.log(a[0])/Math.log(b),r=Math.round(v);return Math.abs(v-r)<1e-12?r:v;},
  FACT:function(a){need(a,1);var n=Math.floor(a[0]),p=1;if(n<0||n>170)throw '#NUM!';for(var i=2;i<=n;i++)p*=i;return p;},
  COMBIN:function(a){need(a,2);var n=Math.floor(a[0]),k=Math.floor(a[1]);if(n<0||k<0||k>n)throw '#NUM!';k=Math.min(k,n-k);var p=1;for(var i=1;i<=k;i++)p=p*(n-k+i)/i;return Math.round(p);},
  PERMUT:function(a){need(a,2);var n=Math.floor(a[0]),k=Math.floor(a[1]);if(n<0||k<0||k>n)throw '#NUM!';for(var p=1,i=0;i<k;i++)p*=n-i;return p;},
  ROUND:function(a){need(a,1,2);var m=Math.pow(10,a[1]||0),v=Math.abs(a[0])*m;return (a[0]<0?-1:1)*Math.round(v+1e-9)/m;},
  INT:function(a){need(a,1);return Math.floor(a[0]);},MOD:function(a){need(a,2);if(!a[1])throw '#DIV/0!';return a[0]-a[1]*Math.floor(a[0]/a[1]);},
  SIN:function(a){need(a,1);return Math.sin(a[0]);},COS:function(a){need(a,1);return Math.cos(a[0]);},TAN:function(a){need(a,1);return Math.tan(a[0]);},
  STDEVP:function(a){return Math.sqrt(FX.VARP(a));},VARP:function(a){var m=FX.AVERAGE(a);return FX.SUM(a.map(function(x){return (x-m)*(x-m);}))/a.length;},
  STDEV:function(a){return Math.sqrt(FX.VAR(a));},VAR:function(a){need(a,2,1e9);return FX.VARP(a)*a.length/(a.length-1);},
  PI:function(a){need(a,0);return Math.PI;}};
var FXARG={LOG:'number, base',COMBIN:'n, k',PERMUT:'n, k',POWER:'number, power',ROUND:'number, digits',MOD:'number, divisor',PI:'',SQRT:'number',ABS:'number',EXP:'number',LN:'number',LOG10:'number',LOG2:'number',FACT:'n',INT:'number',SIN:'radians',COS:'radians',TAN:'radians'};
function need(a,lo,hi){if(a.length<lo||a.length>(hi==null?lo:hi))throw a.length<lo?'…':'#VALUE!';return a.length;}
function fxClean(s){return String(s||'').replace(/[−–]/g,'-').replace(/[×·]/g,'*').replace(/÷/g,'/').replace(/√\s*\(/g,'SQRT(').replace(/√\s*([\d.]+)/g,'SQRT($1)').replace(/π/g,'PI()');}
function fxEval(src){   /* -> a number, or throws '…' (not finished), '#NAME?', '#VALUE!', '#DIV/0!' or '#NUM!'. Order as in a table program: %, then the sign, then ^, then * and /, then + and - */
  var t=fxClean(src).replace(/^\s*=/,'').match(/\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+|[A-Za-z][A-Za-z0-9]*|\S/g)||[],i=0;
  function fin(v){if(v!==v||Math.abs(v)===Infinity)throw '#NUM!';return v;}
  function add(){var v=mul();while(t[i]==='+'||t[i]==='-'){var o=t[i++],r=mul();v=o==='+'?v+r:v-r;}return fin(v);}
  function mul(){var v=pow();while(t[i]==='*'||t[i]==='/'){var o=t[i++],r=pow();if(o==='/'&&r===0)throw '#DIV/0!';v=o==='*'?v*r:v/r;}return fin(v);}
  function pow(){var v=sign();while(t[i]==='^'){i++;v=Math.pow(v,sign());}return fin(v);}
  function sign(){if(t[i]==='-'){i++;return -sign();}if(t[i]==='+'){i++;return sign();}var v=atom();while(t[i]==='%'){i++;v/=100;}return v;}
  function atom(){var x=t[i++];if(x==null)throw '…';
    if(/^[\d.]/.test(x)){var n=+x;if(n!==n)throw '#VALUE!';if(t[i]!=null&&/^[\d.A-Za-z(]/.test(t[i]))throw '#VALUE!';return n;}
    if(x==='('){var v=add();if(t[i]==null)throw '…';if(t[i++]!==')')throw '#VALUE!';if(t[i]==='('||/^[\dA-Za-z]/.test(t[i]||''))throw '#VALUE!';return v;}
    if(/^[A-Za-z]/.test(x)){var f=FX[x.toUpperCase()];if(t[i]==null&&!f)throw Object.keys(FX).some(function(k){return k.indexOf(x.toUpperCase())===0;})?'…':'#NAME?';
      if(!f)throw '#NAME?';if(t[i]==null)throw '…';if(t[i++]!=='(')throw '#NAME?';
      var a=[];if(t[i]===')'){i++;return fin(f(a));}
      for(;;){a.push(add());if(t[i]==null)throw '…';var c=t[i++];if(c===')')break;if(c!==','&&c!==';')throw '#VALUE!';}
      return fin(f(a));}
    throw '#VALUE!';}
  var v=add();if(i<t.length)throw t[i]===')'?'#VALUE!':'#VALUE!';return v;}
function isFx(s){return /^\s*=/.test(String(s||''));}
function fxTry(s){try{return {v:fxEval(s)};}catch(e){if(typeof e!=='string')e='#VALUE!';return {e:e};}}
function fxShow(v){var r=Math.abs(v)>=1e12||(v&&Math.abs(v)<1e-6)?v.toExponential(6).replace(/\.?0+e/,'e'):String(+v.toFixed(8));return r.replace('-','−');}
function fxSplit(s){var out=[''],d=0;String(s).split('').forEach(function(ch){if(ch==='(')d++;if(ch===')')d--;if(!d&&(ch===','||ch===';'))out.push('');else out[out.length-1]+=ch;});return out;}
function num(s){s=String(s);if(isFx(s)){var r=fxTry(s);return r.e?NaN:r.v;}
  s=s.replace(/−/g,'-').replace(/,/g,'').trim();var m=s.match(/^(-?\d*\.?\d+)\s*\/\s*(\d*\.?\d+)$/);return m?(+m[1])/(+m[2]):parseFloat(s);}
/* what the student sees: the result beside the field, and under it the signs and functions for a phone keypad */
var FXKEYS=['+','−','×','÷','^','(',')',',','√('],FXFUN=['COMBIN','FACT','LOG2','LN','EXP','SUM','MAX','ROUND'];
function fxPaint(w){
  var inp=$('.nat input',w);if(!inp)return;var nat=$('.nat',w),v=inp.value,on=isFx(v)&&!inp.disabled,res=$('.fxres',nat),bar=$('.fxbar',w);
  if(!$('.fxgo',nat)){var b=document.createElement('button');b.type='button';b.className='minibtn fxgo';b.dataset.fxgo='1';b.title='Calculate here: start with =';b.setAttribute('aria-label','Start a formula');b.textContent='=';inp.insertAdjacentElement('afterend',b);}
  $('.fxgo',nat).hidden=inp.disabled||isFx(v);
  if(isFx(v)){if(!res){res=document.createElement('output');res.className='fxres';inp.insertAdjacentElement('afterend',res);}
    var parts=w.dataset.list?fxSplit(v):[v],bad=false;
    res.textContent=parts.map(function(p,k){var r=fxTry(k&&!isFx(p)?'='+p:p);if(r.e)bad=r.e;return r.e||fxShow(r.v);}).join(', ');res.classList.toggle('bad',!!bad&&bad!=='…');}
  else if(res)res.remove();
  if(!on){if(bar)bar.remove();return;}
  if(!bar){bar=document.createElement('div');bar.className='fxbar';nat.insertAdjacentElement('afterend',bar);}
  var at=inp.selectionStart==null?v.length:inp.selectionStart,word=(v.slice(0,at).match(/[A-Za-z][A-Za-z0-9]*$/)||[''])[0].toUpperCase();
  var hit=word?Object.keys(FX).filter(function(k){return k.indexOf(word)===0;}):[],inside=(v.slice(0,at).match(/([A-Za-z][A-Za-z0-9]*)\([^()]*$/)||[])[1];
  var fs=hit.length?hit:FXFUN,html=(hit.length?'':FXKEYS.map(function(k){return '<button type="button" data-fxk="'+k+'">'+k+'</button>';}).join(''))+
    fs.map(function(k){return '<button type="button" class="fxf" data-fxk="'+k+'('+(k==='PI'?')':'')+'"'+(word?' data-cut="'+word.length+'"':'')+'>'+k+'</button>';}).join('')+
    (inside&&FX[inside.toUpperCase()]?'<span class="fxhelp">'+inside.toUpperCase()+'('+(FXARG[inside.toUpperCase()]||'number, number, …')+')</span>':'');
  if(bar._h!==html){bar.innerHTML=html;bar._h=html;}}
function fxPut(inp,t,cut){var a=inp.selectionStart==null?inp.value.length:inp.selectionStart,b=inp.selectionEnd==null?a:inp.selectionEnd,s=a-(cut||0);
  inp.value=inp.value.slice(0,s)+t+inp.value.slice(b);inp.focus({preventScroll:true});try{inp.setSelectionRange(s+t.length,s+t.length);}catch(_){}
  inp.dispatchEvent(new Event('input',{bubbles:true}));}
document.addEventListener('mousedown',function(e){if(e.target.closest&&e.target.closest('[data-fxk],[data-fxgo]'))e.preventDefault();});   /* the field keeps the focus and the keypad stays */
document.addEventListener('click',function(e){
  var k=e.target.closest('[data-fxk]');if(k){fxPut($('.nat input',k.closest('.wg')),k.dataset.fxk,+k.dataset.cut||0);return;}
  var g=e.target.closest('[data-fxgo]');if(g){var inp=$('.nat input',g.closest('.wg')),v=inp.value;inp.setSelectionRange(0,v.length);fxPut(inp,'='+v);}});
document.addEventListener('keyup',function(e){if(e.target.matches&&e.target.matches('.wg.q .nat input')&&/^Arrow|Home|End/.test(e.key))fxPaint(e.target.closest('.wg'));});

/* ---------- no scrolling past an answer without a dot ---------- */
var HANDSCROLL=0,LASTY=window.pageYOffset;
['wheel','touchmove'].forEach(function(ev){window.addEventListener(ev,function(e){if(!(e.target.closest&&e.target.closest('#side,#pins,#gcalc,textarea,.igraph')))HANDSCROLL=Date.now();},{passive:true,capture:true});});
window.addEventListener('keydown',function(e){if(/^(ArrowDown|PageDown|End| )$/.test(e.key)&&!(e.target.matches&&e.target.matches('input,textarea,button,select')))HANDSCROLL=Date.now();},true);
function needsDot(w){return hasKey(w)&&!isTwin(w)&&!waiting(w)&&!S.q['rt-'+w.id]&&!!answerOf(w)&&!confOf(w)&&!isFinal(w);}
/* the first answered question without a dot in the open topic: its head stays on the screen */
function dotGate(){
  var u=$('.unit.open');if(!u||!$('#view-read').classList.contains('on'))return null;
  var qs=$$('.lead .wg.q,.tunit.open .wg.q',u);
  for(var i=0;i<qs.length;i++){var w=qs[i];if(w.offsetParent&&needsDot(w))return w;}
  return null;}
window.addEventListener('scroll',function(){
  var y=window.pageYOffset,from=LASTY;LASTY=y;var now=Date.now();
  if(y<=from||now-HANDSCROLL>700)return;HANDSCROLL=now;                              /* the run-out of a swipe counts as the same swipe */
  var w=dotGate();if(!w)return;
  var max=w.getBoundingClientRect().top+y-topOff()-4;if(y<=max+1||from>max+40)return;   /* the reader was past it already: leave the page alone */
  var h=document.documentElement;h.style.overflow='hidden';window.scrollTo(0,max);LASTY=max;setTimeout(function(){h.style.overflow='';},90);
  var c=$('.conf',w);if(c){c.classList.remove('ask');void c.offsetWidth;c.classList.add('ask');}
  if(now-(dotGate._t||0)>2500){dotGate._t=now;toast('How sure are you? Choose a dot to go on');}
},{passive:true});

/* ---------- the page stays where it is when something above or around the reader is drawn again ---------- */
function keepPlace(fn){
  var el=null,line=topOff()+8,a=document.activeElement&&document.activeElement.closest?document.activeElement.closest('.wg'):null;
  if(a&&a.getBoundingClientRect().bottom>line&&a.getBoundingClientRect().top<window.innerHeight)el=a;
  if(!el){var all=$$('.unit.open .tunit.open .wg.q,.unit.open .lead .wg.q,.unit.open .tunit.open .note,.unit.open .tunit.open p,.unit.open .tunit.open .evalbar');
    for(var i=0;i<all.length;i++){var r=all[i].getBoundingClientRect();if(r.height&&r.bottom>line&&r.top<window.innerHeight&&(!el||all[i].id||all[i].closest('.wg.twin'))){el=all[i].closest('.wg.twin')||all[i];if(r.top>=line-2||el.id)break;}}}
  var was=el?el.getBoundingClientRect().top:0,out=fn();
  if(el&&el.isConnected){var d=el.getBoundingClientRect().top-was;if(Math.abs(d)>1){window.scrollBy(0,d);LASTY=window.pageYOffset;}}
  return out;}

/* ---------- evaluate each topic ---------- */
function lastTopic(unit){var ts=$$('.tunit',unit);return ts.length?ts[ts.length-1]:null;}
function scopeOf(w){var tu=w.closest('.tunit');if(tu)return tu;var u=w.closest('.unit');return u?lastTopic(u):null;}
function topicKey(tu){var u=tu.closest('.unit');return 'ev-'+u.dataset.s+'-t'+tu.dataset.t;}
function evaluatedT(tu){var r=tu&&S.q[topicKey(tu)];return !!(r&&r.c==='ev');}
function hasKey(w){return !!(w.dataset.key||w.dataset.nat);}
function isTwin(w){return !!w.dataset.twin;}
function topicQs(tu){
  var qs=$$('.wg.q',tu).filter(function(w){return hasKey(w)&&!isTwin(w);});
  var u=tu.closest('.unit');
  if(u&&tu===lastTopic(u))qs=$$('.lead .wg.q',u).filter(hasKey).concat(qs);
  return qs;
}
function answerOf(w){var r=S.q[w.id];return r&&r.c?String(r.c):'';}
function listVals(s){
  if(isFx(s))return fxSplit(s).map(function(x){return num(isFx(x)?x:'='+x);});
  s=String(s||'').replace(/[−–]/g,'-').replace(/[{}()\[\]]/g,' ').replace(/\b[a-z]\s*=\s*/gi,' ').replace(/\band\b/gi,',');
  return s.split(/[,;\s]+/).filter(function(x){return x!=='';}).map(function(x){return num(x);});}
function listRight(c,key,ordered){
  var a=listVals(c),b=listVals(key);
  if(!a.length||a.length!==b.length||a.some(function(v){return !isFinite(v);}))return false;
  if(!ordered){a=a.slice().sort(function(x,y){return x-y;});b=b.slice().sort(function(x,y){return x-y;});}
  return a.every(function(v,i){return Math.abs(v-b[i])<=Math.max(1e-9,Math.abs(b[i])*0.005+0.0051);});}
function isRight(w,c){
  if(w.dataset.list)return listRight(c,w.dataset.nat,!!w.dataset.ordered);
  if(w.dataset.nat){var got=num(c);if(!isFinite(got))return false;
    if(w.dataset.lo!=null&&w.dataset.lo!==''){return got>=+w.dataset.lo-1e-9&&got<=+w.dataset.hi+1e-9;}
    var key=num(w.dataset.nat);return Math.abs(got-key)<=Math.max(1e-9,Math.abs(key)*0.005+0.0051);}
  return c.split('').sort().join('')===keyOf(w).split('').sort().join('');
}
function savedMsg(w){return 'Answer saved. It is checked when you evaluate'+(w.classList.contains('exam')?' your GATE answer.':' this topic.');}
function pick(opt){
  var w=opt.closest('.wg');if(!w)return;
  if(locked(w))return;
  if(isTwin(w)){twinPick(w,opt);return;}
  var tu=scopeOf(w);if(tu&&evaluatedT(tu)&&!waiting(w))return;
  var box=opt.closest('.opts');
  if(box.classList.contains('multi'))opt.classList.toggle('sel');
  else $$('.opt',box).forEach(function(o){o.classList.toggle('sel',o===opt);});
  var c=$$('.opt.sel',box).map(function(o){return o.dataset.o;}).join('');
  if(waiting(w)){S.q[w.id]={c:c,w:1};save();return;}
  S.q[w.id]={c:c};save();
  msg(w,c?savedMsg(w)+(box.classList.contains('multi')?' MSQ: choose every right option.':''):'','saved');
  if(tu)evalBar(tu);
}
function gradeMulti(w){}
function gradeNat(w){var inp=$('.nat input',w);if(inp)natSave(w,inp.value);}
/* the format of a list answer is said while typing: as many numbers as the key has, split by commas */
function listHint(w,v){
  if(!w.dataset.list||!String(v||'').trim())return '';
  var a=listVals(v),n=w.dataset.nat.split(',').length;
  if(a.length===n&&a.every(isFinite))return '';
  return 'Write '+n+' numbers as '+'abcdef'.slice(0,n).split('').join(',')+(w.dataset.ordered?', in this order.':'.');}
function natSave(w,v){
  if(locked(w))return;
  if(isTwin(w)){if(twinGraded(w))return;S.q[w.id]={c:String(v||'').trim()};save();msg(w,listHint(w,v),'saved');return;}
  if(waiting(w)){S.q[w.id]={c:String(v||'').trim(),w:1};save();return;}
  var tu=scopeOf(w);if(tu&&evaluatedT(tu))return;
  S.q[w.id]={c:String(v||'').trim()};save();
  msg(w,String(v||'').trim()?(listHint(w,v)||savedMsg(w)):'','saved');
  if(tu)evalBar(tu);
}
document.addEventListener('input',function(e){if(e.target.matches('.wg.q .nat input')){natSave(e.target.closest('.wg'),e.target.value);fxPaint(e.target.closest('.wg'));}});
function natKeyText(w){if(w.dataset.list)return w.dataset.nat.split(',').join(', ');return w.dataset.lo&&w.dataset.lo!==w.dataset.hi?w.dataset.lo+' to '+w.dataset.hi:w.dataset.nat;}
function showNat(w,c){
  var inp=$('.nat input',w),ok=isRight(w,c);
  if(inp){inp.value=c;inp.disabled=true;inp.classList.toggle('ok',ok);inp.classList.toggle('no',!ok);}
  w.classList.add('marked');
  msg(w,ok?'✓ Correct':(c?'✗ Not quite. The answer is '+natKeyText(w)+'.':'✗ Not answered. The answer is '+natKeyText(w)+'.'),ok?'good':'badc');
  score(w,ok);openReveal(w);fxPaint(w);
}
function restoreIn(root){
  $$('.wg.q.twin',root).forEach(paintTwin);
  $$('.wg.q',root).forEach(function(w){
    if(isTwin(w))return;
    var c=answerOf(w),tu=scopeOf(w),ev=tu&&evaluatedT(tu)&&hasKey(w);
    w.classList.remove('marked');
    $$('.opt',w).forEach(function(o){o.classList.remove('sel','right','wrong','miss');});
    var inp=$('.nat input',w);if(inp){inp.disabled=false;inp.classList.remove('ok','no');inp.value=c;}
    var qm=$('.qmsg',w);if(qm){qm.textContent='';qm.className='qmsg';}
    var sc=$('.wh .sc',w);if(sc){sc.textContent='';sc.className='sc';}
    if(ev&&!waiting(w)){
      if(w.dataset.nat){showNat(w,c);return;}
      grade(w,c?c.split(''):[],true);
      if(!c)msg(w,'✗ Not answered. The answer is '+keyOf(w).split('').map(function(x){return '('+x+')';}).join(' and ')+'.','badc');
      return;
    }
    if(c){$$('.opt',w).forEach(function(o){o.classList.toggle('sel',c.indexOf(o.dataset.o)>=0);});msg(w,savedMsg(w),'saved');}
  });
  $$('.wg.q',root).forEach(function(w){if(!isTwin(w))paintAgain(w);paintConf(w);if(w.dataset.nat)fxPaint(w);});
  addNoteBoxes(root);
  $$('.trynew',root).forEach(paintSelf);
  var tus=root.classList&&root.classList.contains('tunit')?[root]:$$('.tunit',root);
  tus.forEach(evalBar);
  var u=root.closest&&root.closest('.unit');if(u)syncExam(u);
}
/* ---------- twins: the same question with new values, inside the wrong-answer card, graded on its own ---------- */
function twinGraded(w){var r=S.q[w.id];return !!(r&&r.g);}
function twinPick(w,opt){
  if(twinGraded(w)||locked(w))return;var box=opt.closest('.opts');
  if(box.classList.contains('multi'))opt.classList.toggle('sel');
  else $$('.opt',box).forEach(function(o){o.classList.toggle('sel',o===opt);});
  S.q[w.id]={c:$$('.opt.sel',box).map(function(o){return o.dataset.o;}).join('')};save();if($('.qmsg',w).textContent)msg(w,'\u00a0','');}
function paintTwin(w){
  var c=answerOf(w),g=twinGraded(w),bar=$('.twinbar',w);
  if(!bar){bar=document.createElement('div');bar.className='twinbar';var qm=$('.qmsg',w);qm.parentNode.insertBefore(bar,qm.nextSibling);}
  w.classList.remove('marked');w.classList.toggle('graded',g);
  $$('.opt',w).forEach(function(o){o.classList.remove('sel','right','wrong','miss');});
  var inp=$('.nat input',w);if(inp){inp.disabled=false;inp.classList.remove('ok','no');inp.value=c;}
  var d=$('details.reveal',w);if(d&&!g)d.open=false;
  var sc=$('.wh .sc',w);if(sc){sc.textContent='';sc.className='sc';}
  msg(w,'','');
  if(g){if(w.dataset.nat)showNat(w,c);else grade(w,c?c.split(''):[],true);delete S.lab[w.id];
    bar.innerHTML='<button type="button" class="btn" data-twinre="1">Clear and try again</button>';}
  else{if(c)$$('.opt',w).forEach(function(o){o.classList.toggle('sel',c.indexOf(o.dataset.o)>=0);});
    bar.innerHTML='<button type="button" class="btn primary" data-twingo="1">Check my answer</button>';}
  paintConf(w);if(w.dataset.nat)fxPaint(w);
}
function twinsHome(root){$$('.wg.twin',root).forEach(function(w){var h=document.querySelector('.twinhome[data-for="'+w.dataset.twin+'"]');if(h)h.appendChild(w);});}
function twinOf(w){var u=w.closest('.unit');return u?$('.twinhome[data-for="'+w.id+'"] .wg.twin',u):null;}
document.addEventListener('click',function(e){
  var g=e.target.closest('[data-twingo]');if(g){var w=g.closest('.wg'),c=answerOf(w);
    if(!c){msg(w,w.dataset.nat?'Type your answer first.':'Choose an answer first.','');return;}
    var hint=listHint(w,c);if(hint){msg(w,hint,'');return;}
    S.q[w.id]={c:c,g:1,r:isRight(w,c)?1:0};logAttempts([w]);save(true);paintTwin(w);return;}
  var r=e.target.closest('[data-twinre]');if(r){var w2=r.closest('.wg');S.q[w2.id]={c:''};delete S.q['cf-'+w2.id];save(true);paintTwin(w2);}
});
function syncExam(u){var t=lastTopic(u);u.classList.toggle('exev',!!(t&&evaluatedT(t)));}
function stemPreview(w){var p=$('.wb>p',w);return p?p.innerHTML.replace(/<(\/?)(b|a|button)\b[^>]*>/g,'<$1span>'):'';}   /* with its formulas; the line is cut by the page */
function wrongCard(w){
  var c=answerOf(w),key=w.dataset.nat||keyOf(w),wb=$('.wb',w),stem=[];
  [].forEach.call(wb.children,function(n){
    if(n.matches('.opts,.qmsg,details,.nat,.btn,button,[data-tosol],.phint,.again,.unote'))return;
    stem.push(n.outerHTML);});
  var body='';
  if(w.dataset.nat){
    body='<div class="wnat"><span class="you"><b>Yours</b>'+(c?esc(c)+(isFx(c)?' = '+(w.dataset.list?listVals(c).map(fxShow).join(', '):fxShow(num(c))):''):'<i>not answered</i>')+'</span><span class="key"><b>Answer</b>'+esc(natKeyText(w))+'</span></div>';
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
  /* the same score and the same list: draw only the twins again, so nothing under the reader is taken out and put back */
  var sig=ev?JSON.stringify(qs.map(function(w){var r=S.q[w.id]||{};return [w.id,r.c||'',r.w?1:0];})):'';
  if(ev&&bar._sig===sig){$$('.wg.twin',bar).forEach(paintTwin);return;}
  twinsHome(bar);
  var tall=bar.offsetHeight;bar.style.minHeight='';bar._sig=sig;
  if(!ev){
    bar.innerHTML='<div class="evh">'+(isGate?'Evaluate the GATE question':isPrac?'Evaluate the practice questions':'Evaluate this topic')+'</div><p>'+
      (isGate?(ans?'Your answer is saved: ':'Not answered yet: ')+what+'.':what+'. The answers'+(isPrac?' and worked solutions':'')+' open after you evaluate.')+'</p>'+
      '<button type="button" class="btn primary" data-evalt="'+topicKey(tu)+'">'+(isGate?'Evaluate my GATE answer':isPrac?'Evaluate practice':'Evaluate topic')+'</button>'+
      (left.length?'<div class="unans"><div class="ua-h">'+(left.length===1?'1 question not answered yet':left.length+' questions not answered yet')+'</div>'+
        left.map(function(w){return '<button type="button" class="ua" data-gotoq="'+w.id+'"><b>'+esc(label(w).replace(/^GATE question · /,'GATE · ').split(' · paper')[0])+'</b><span>'+stemPreview(w)+'</span><i>Go to ▴</i></button>';}).join('')+'</div>':'');
    /* a list that gets shorter under the reader would pull the page up */
    if(tall)bar.style.minHeight=tall+'px';
  }else{
    var ok=qs.filter(rightNow).length,again=qs.filter(waiting);
    var bad=qs.filter(function(w){return !waiting(w)&&!isRight(w,answerOf(w));});
    bar.innerHTML='<div class="evh">'+(isGate?'GATE question':isPrac?'Practice score':'Topic score')+'</div><p class="evscore"><b>'+ok+' / '+qs.length+'</b> correct'+
      (left.length?' · '+left.length+' not answered':'')+'</p>'+
      (again.length?'<p class="againline">'+(again.length===1?'1 question waits':again.length+' questions wait')+' for a second try. Each has a hint.</p>':'')+
      '<button type="button" class="btn" data-reevalt="'+topicKey(tu)+'">Clear my answers and try again</button>'+
      (bad.length?'<div class="wronglist"><div class="wl-h">'+(bad.length===1?'1 question to look at again':bad.length+' questions to look at again')+'</div>'+
        bad.map(wrongCard).join('')+'</div>':'');
    $$('.wronglist>.wrong',bar).forEach(function(card,k){var t=twinOf(bad[k]);if(t){card.appendChild(t);paintTwin(t);}});
    schedule(bar);
  }
}
/* ---------- the attempt log: one entry for each graded answer, on the device and in the cloud; a retry adds one ---------- */
var ATKEY=KEY+'_att',ATT={},ATT_URL=CLOUD_URL.replace(/universal\.json$/,'attempts.json');
try{ATT=JSON.parse(localStorage.getItem(ATKEY)||'{}')||{};}catch(_){ATT={};}
function saveAtt(){try{localStorage.setItem(ATKEY,JSON.stringify(ATT));}catch(_){}}
function pushAtt(o){if(!Object.keys(o).length||navigator.onLine===false)return;
  fetch(ATT_URL,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify(o),keepalive:JSON.stringify(o).length<6e4}).catch(function(){});}
function logAttempts(ws){
  var now=Date.now(),seen={},o={};Object.keys(ATT).forEach(function(k){var q=ATT[k].q;seen[q]=Math.max(seen[q]||0,ATT[k].n||1);});
  ws.forEach(function(w,i){
    var u=w.closest('.unit'),tu=scopeOf(w),c=answerOf(w),id='a'+now.toString(36)+(i<36?'0':'')+i.toString(36)+Math.random().toString(36).slice(2,5);
    seen[w.id]=(seen[w.id]||0)+1;
    o[id]=ATT[id]={id:id,q:w.id,sid:u?u.dataset.s:'',sec:u?secName(u.dataset.s):'',topic:tu?txt($('.th h4',tu)):'',
      k:isTwin(w)?'twin':w.classList.contains('exam')?'exam':w.classList.contains('prac')?'prac':'check',
      c:c,val:isFx(c)?listVals(c).map(function(x){return isFinite(x)?+x.toPrecision(12):'?';}).join(','):null,conf:confOf(w),key:w.dataset.nat||keyOf(w),ok:isRight(w,c)?1:0,n:seen[w.id],t:now,day:'__DAYLABEL__'};});
  saveAtt();pushAtt(o);}
function pullAtt(){
  if(navigator.onLine===false)return;
  fetch(ATT_URL,{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(rem){
    rem=rem&&typeof rem==='object'?rem:{};var ch=false,mine={};
    Object.keys(rem).forEach(function(k){if(!ATT[k]&&rem[k]&&rem[k].q){ATT[k]=rem[k];ch=true;}});
    Object.keys(ATT).forEach(function(k){if(!rem[k])mine[k]=ATT[k];});
    if(ch)saveAtt();pushAtt(mine);
  }).catch(function(){});}
function topicByKey(k){var m=k.match(/^(?:ev|td)-(.+)-t(\d+)$/);if(!m)return null;var u=document.getElementById(m[1]);return u?$('.tunit[data-t="'+m[2]+'"]',u):null;}
function evaluateTopic(k,btn){
  var tu=topicByKey(k);if(!tu)return;var qs=topicQs(tu);
  var left=qs.filter(function(w){return !answerOf(w);}).length;
  if(left&&!btn.dataset.sure){btn.dataset.sure='1';btn.textContent='Evaluate anyway';
    var p=document.createElement('p');p.className='evwarn';p.textContent=left+(left===1?' question is':' questions are')+' not answered yet.';
    btn.parentNode.insertBefore(p,btn);return;}
  qs.forEach(function(w){var c=answerOf(w);S.q[w.id]={c:c,ok:isRight(w,c)?1:0};S.lab[w.id]=label(w);});
  logAttempts(qs);
  /* a practice problem that is wrong on the first try: a hint and a second try, the answer stays closed */
  qs.forEach(function(w){var r=S.q[w.id];if(w.classList.contains('prac')&&!r.ok&&phint(w)){r.w=1;delete S.q['cf-'+w.id];}});
  S.q[k]={c:'ev',t:Date.now()};
  save(true);var u=tu.closest('.unit');restoreIn($('.ubody>.in',u));paint();noteProgress();
  setTimeout(function(){var b=$('.evalbar',tu);if(b)scrollTo_(b);},40);
}
function retryTopic(k,btn){
  if(!btn.dataset.sure){btn.dataset.sure='1';btn.textContent='Tap again to clear this topic';return;}
  var tu=topicByKey(k);if(!tu)return;
  topicQs(tu).forEach(function(w){S.q['rt-'+w.id]={c:'1'};S.q[w.id]={c:''};delete S.lab[w.id];delete S.q['cf-'+w.id];delete S.q['cf-'+w.id+'t'];if(S.q[w.id+'t'])S.q[w.id+'t']={c:''};});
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

function refreshAfterSync(){   /* news from the cloud: draw again, and the reader sees no jump */
  keepPlace(function(){
    paint();resume();
    $$('.unit.open .ubody>.in').forEach(function(inn){if(inn.dataset.ok)restoreIn(inn);});
    BOOK.parts.forEach(function(p,pi){var m=$('#part-'+pi);if(m&&S.open['p'+pi])toggle(m,true);});
    syncOpenUI();});
  if($('#view-cards')&&$('#view-cards').classList.contains('on'))deck();
  if($('#view-saved')&&$('#view-saved').classList.contains('on'))savedView();
  paintSync();}

/* ---------- topic-level progress ---------- */
var TOPICS=null,DONE_N=0,DONE_TOT=0;
function topicCounts(){
  if(!TOPICS){TOPICS={};Object.keys(SEC).forEach(function(id){TOPICS[id]=((BOOK.secs[id]||'').match(/class="tunit/g)||[]).length||1;});}
  return TOPICS;}
function topicDone(sid,t){
  if(doneMap()[sid])return true;
  var e=S.q['ev-'+sid+'-t'+t],d=S.q['td-'+sid+'-t'+t];return !!((e&&e.c==='ev')||(d&&d.c==='done'));}
function paint(){
  var dm=doneMap(),tc=topicCounts(),tot=0,dn=0;
  Object.keys(SEC).forEach(function(id){for(var t=0;t<tc[id];t++){tot++;if(topicDone(id,t))dn++;}});
  DONE_N=dn;DONE_TOT=tot;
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
function topOff(){var st=document.body.classList.contains('strip')&&document.getElementById('nstrip');
  return document.getElementById('top').offsetHeight+6+(st?st.offsetHeight:0);}
function smoothTo(el){
  var want=-1;
  requestAnimationFrame(function(){requestAnimationFrame(function(){
    var y=el.getBoundingClientRect().top+window.pageYOffset-topOff();want=Math.max(0,y);
    window.scrollTo({top:want,behavior:'smooth'});});});
  /* a section above may still close while the page scrolls: look once more, but only if the page is still where this jump left it */
  var t0=Date.now();clearTimeout(smoothTo._t);
  smoothTo._t=setTimeout(function(){if(HANDS>t0||!el.isConnected||Math.abs(window.pageYOffset-want)>4)return;var d=el.getBoundingClientRect().top-topOff();
    if(Math.abs(d)>8)window.scrollBy({top:d,behavior:'smooth'});},750);
}
var HANDS=0;['wheel','touchstart','pointerdown','keydown'].forEach(function(ev){window.addEventListener(ev,function(){HANDS=Date.now();},{passive:true,capture:true});});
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
    if(u){S.q['td-'+u.dataset.s+'-t'+cur.dataset.t]={c:'done',t:Date.now()};save(true);paint();noteProgress();
      var op=$('.tunit.open',u);if(op){redrawGraphs(op);smoothTo(op);}}
    return;}
  var tick=e.target.closest('[data-tick]');
  if(tick){setTimeout(noteProgress,40);var id=tick.dataset.tick;if(doneMap()[id])setTimeout(function(){goNextSection(id);},60);return;}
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
  markTerms(inn);
  setupCode(inn);
  paint();
}

/* ---------- auto pin: a question names a table or a figure that is scrolled away; pin it, but only once ---------- */
var APKEY=KEY+'_autopin',apT=null;
function autoPin(){
  var u=$('.unit.open');if(!u||!$('#view-read').classList.contains('on'))return;
  var done={};try{done=JSON.parse(localStorage.getItem(APKEY)||'{}')||{};}catch(_){}
  $$('.tunit.open .wg.q',u).forEach(function(w){
    if(w.classList.contains('twin')||!w.offsetParent)return;
    var r=w.getBoundingClientRect(),stem=$('.wb',w);if(r.top<topOff()||r.top>window.innerHeight*0.8||!stem||$('.tblwrap,.fig',stem))return;
    var m=stem.textContent.match(/\b(?:table|tree|figure|diagram)\b(?=[^.?]*\babove\b)|\b(?:this|the(?: same| move)?) (?:table|tree|figure|diagram)\b/i);if(!m)return;
    var sel=/table/i.test(m[0])?'.tblwrap':'.fig';
    var before=$$(sel,w.closest('.tunit')).filter(function(f){return !f.closest('.wg')&&f.offsetParent&&(f.compareDocumentPosition(w)&Node.DOCUMENT_POSITION_FOLLOWING);});
    var el=before[before.length-1];if(!el||el.getBoundingClientRect().bottom>topOff())return;
    var key=u.dataset.s+':'+w.closest('.tunit').dataset.t+':'+sel+before.length;if(done[key])return;
    done[key]=1;try{localStorage.setItem(APKEY,JSON.stringify(done));}catch(_){}
    pinIt(el);var p=$('#pins .pin');if(p){freePin(p);p.style.top=Math.max(0,window.innerHeight-p.offsetHeight-76)+'px';}});}
window.addEventListener('scroll',function(){clearTimeout(apT);apT=setTimeout(autoPin,250);},{passive:true});

/* ---------- long-press to pin; drag and resize the pins ---------- */
var PIN_SEL='.fig:not(.pending),.cue .cimg,.tblwrap,.dm,.pin-me';
var pressT=null,pressEl=null,pressX=0,pressY=0,pressFired=false;
function pinnable(t){
  if(!t||t.closest('#pins,.pin,#gcalc,#lb,.card3d,#side,#nstrip,#gtimer'))return null;
  var g=t.closest('.igraph');if(g)return t.closest('canvas,.ig-leg')?null:g;
  return t.closest(PIN_SEL);}
function txt(n){return n?n.textContent.replace(/\s+/g,' ').trim():'';}
function shortT(t,n){t=t||'';return t.length>n?t.slice(0,n-1).replace(/[\s,;:·]+$/,'')+'…':t;}
function pinContext(el){
  var nt=el.closest('.note');if(nt)return shortT(txt($('.nh',nt)).replace(/^(See it|Just look|Rules card) · /,''),42);
  var w=el.closest('.wg');
  if(w){if(w.classList.contains('exam'))return shortT(label(w).replace(/^GATE question · /,'').replace(/^GATE DA /,'GATE ').split(/ · (paper|MCQ|MSQ|NAT)/)[0],34);
    return shortT(label(w).split(' · ')[0],30);}
  var tu=el.closest('.tunit');if(tu)return shortT(txt($('.th h4',tu)),42);
  return '';}
function pinTitle(el){
  if(el.matches('.igraph'))return 'Graph · '+(el.dataset.title||'');
  var name='';
  var cap=el.closest('.tcap');
  if(cap)name='Table '+txt($('figcaption',cap));
  else if(el.matches('.tblwrap')){
    var prev=el.previousElementSibling;
    if(prev&&prev.matches('p')&&prev.children.length===1&&prev.firstElementChild.matches('b')&&txt(prev).length<40)name='Table '+txt(prev);
    else name='Table ('+shortT($$('th',el).map(txt).filter(Boolean).join(', '),34)+')';}
  else if(el.matches('.dm'))name='Equation';
  else if(el.closest('.cue')){var cu=el.closest('.cue');name=cu.id?cu.id.replace(/^cue-/,'').replace(/-/g,' '):'Picture';name=name.charAt(0).toUpperCase()+name.slice(1);}
  else{var im=$('img',el);name=shortT(im&&im.alt?im.alt.split(/[;:.]/)[0]:'Figure',48);}
  var ctx=pinContext(el);
  return name+(ctx&&ctx!==name?' · '+ctx:'');}
function wideOK(){return window.innerWidth>=1100;}
function sideOn(){return wideOK()&&(document.body.classList.contains('lay-left')||document.body.classList.contains('lay-right'));}
function pinHost(){
  if(sideOn()){buildSide();return $('#side-pins');}
  var box=$('#pins');if(!box){box=document.createElement('div');box.id='pins';document.body.appendChild(box);}return box;}
function redock(){
  var host=pinHost();
  $$('.pin').forEach(function(p){if(p.parentNode===host)return;
    p.classList.remove('free','sized');p.style.cssText='';host.appendChild(p);fitPin(p);
    var g=$('.igraph',p);if(g)drawGraph(g);});}
function fitPin(p){
  /* fit the content to the pin in both directions: never a scroll bar; a resized pin may also zoom up (to 3x) */
  var z=$('.pinz',p),b=$('.pinb',p);if(!z||!b||$('.igraph',z))return;
  z.style.zoom='';
  var W=b.clientWidth-2,H=b.clientHeight-2,nw=z.scrollWidth,nh=z.scrollHeight;
  if(!W||!H||!nw||!nh)return;
  var s=Math.min(W/nw,H/nh);
  s=p.classList.contains('sized')?Math.min(3,s):Math.min(1,s);
  s=Math.max(.3,s);
  if(Math.abs(s-1)>.02)z.style.zoom=String(s);
}
function pinIt(el){
  var box=pinHost(),docked=box.id==='side-pins';
  var c=el.cloneNode(true);c.removeAttribute('id');c.classList.remove('pressing');
  $$('img[data-i]',c).forEach(function(im){var d=BOOK.imgs[im.dataset.i];if(d)im.src=d;});
  $$('[id]',c).forEach(function(n){n.removeAttribute('id');});
  var title=pinTitle(el),isG=el.matches('.igraph');
  if(isG)c.removeAttribute('data-ok');
  var p=document.createElement('div');p.className='pin'+(isG?' gpin':'');
  if(isG&&!docked)p.style.width='min(24rem,calc(100vw - 1rem))';
  p.innerHTML='<div class="pinh" data-pindrag title="'+esc(title)+'"><span>'+esc(title)+'</span><button type="button" data-pinfit aria-label="Fit to content">⤢</button>'+
    '<button type="button" data-pinx aria-label="Remove pin">✕</button></div><div class="pinb"><div class="pinz"></div></div>'+
    '<span class="pingrip" data-pingrip aria-label="Resize"></span>';
  $('.pinz',p).appendChild(c);
  box.insertBefore(p,docked?($('.pin',box)||null):box.firstChild);
  var all=$$('.pin',box);while(all.length>(docked?12:3)){all[all.length-1].remove();all=$$('.pin',box);}
  if(isG){var g2=$('.igraph',p);g2._st={fn:el._st?el._st.fn:null,x:el._st?el._st.x:0};initGraphs(p);}
  $$('img',p).forEach(function(im){if(!im.complete)im.addEventListener('load',function(){fitPin(p);},{once:true});});
  fitPin(p);
  toast(docked?'Pinned in the side view: '+title:'Pinned: '+title);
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
  var p=(grip||bar).closest('.pin');if(p.closest('#side-pins'))return;freePin(p);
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
    '</div>';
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

/* ---------- graphs: only the graph and its legend (drag on the graph, tap the legend) ---------- */
/* several named curves over one axis: curves [name, function, colour name]; x moves in steps; read(x) is the bold line */
function lineg(o){o.kind='lines';return o;}
/* a climb from 0 to 10: what lies left and right of x; the two are equal at the median */
function halfg(f){return lineg({curves:[['left side',f,'must'],['right side',function(x){return 1-f(x);},'teal']],xr:[0,10],yr:[0,1.06],x0:3,step:0.1,ticks:[0,2,4,6,8,10],ylab:[0,0.5,1],
  read:function(x){return 'x = '+fmt4(x)+':  left '+fmt4(f(x))+',  right '+fmt4(1-f(x));}});}
/* one weight, true value 2; s = sum of the x^2, v = variance of the noise: bias^2 and variance of the ridge weight */
function priceg(s,v){var B=function(l){return Math.pow(2*l/(s+l),2);},V=function(l){return v*s/((s+l)*(s+l));};
  return lineg({curves:[['squared bias',B,'must'],['variance',V,'teal'],['sum',function(l){return B(l)+V(l);},'vio']],xr:[0,10],yr:[0,2.4],x0:4,step:0.1,ticks:[0,2,4,6,8,10],ylab:[0,1,2],
    read:function(l){return 'λ = '+fmt4(l)+':  '+B(l).toFixed(2)+' + '+V(l).toFixed(2)+' = '+(B(l)+V(l)).toFixed(2);}});}
/* P is true with the chance p, Q with the chance q(p), independently: how often each formula is true */
function rowsg(q){var A=function(p){return p*q(p);},I=function(p){return 1-p+p*q(p);},E=function(p){return p*q(p)+(1-p)*(1-q(p));};
  return lineg({curves:[['if and only if',E,'must'],['if … then',I,'teal'],['both true',A,'dim']],xr:[0,1],yr:[0,1.06],x0:0.3,step:0.05,ticks:[0,0.25,0.5,0.75,1],ylab:[0,0.5,1],
    read:function(p){return 'p = '+fmt4(p)+':  ⇔ '+fmt4(E(p))+',  ⇒ '+fmt4(I(p))+',  ∧ '+fmt4(A(p));}});}
/* two neighbour squares, for small n only */
var SQN={xr:[0,12],x0:4,step:1,ticks:[0,2,4,6,8,10,12]};
function sqg(o){for(var k in SQN)o[k]=SQN[k];return lineg(o);}
var GRAPHS={
  halves:{head:'a climb from 0 to 10; across: x',fns:{'straight':halfg(function(x){return x/10;}),'slow start':halfg(function(x){return x*x/100;}),'fast start':halfg(function(x){return 1-(1-x/10)*(1-x/10);})}},
  price:{head:'one weight, true value 2; across: λ',fns:{'much noise':priceg(4,8),'little noise':priceg(4,2),'more examples':priceg(12,8)}},
  rows:{head:'P and Q independent; across: how often P is true',fns:{'Q as often as P':rowsg(function(p){return p;}),'Q half of the time':rowsg(function(){return 0.5;}),'Q always':rowsg(function(){return 1;})}},
  squares:{head:'two neighbours n and n + 1; across: n',fns:{
    'their sum':sqg({curves:[['smaller square',function(n){return n*n;},'teal'],['sum of both',function(n){return n*n+(n+1)*(n+1);},'must']],yr:[0,330],ylab:[0,100,200,300],
      read:function(n){return n+'² + '+(n+1)+'²:  '+n*n+' + '+(n+1)*(n+1)+' = '+(n*n+(n+1)*(n+1));}}),
    'their gap':sqg({curves:[['smaller number',function(n){return n;},'teal'],['gap of the squares',function(n){return 2*n+1;},'must']],yr:[0,27],ylab:[0,5,10,15,20,25],
      read:function(n){return (n+1)+'² − '+n+'²:  '+(n+1)*(n+1)+' − '+n*n+' = '+(2*n+1);}})}}
};
var GPAD={l:36,r:12,t:14,b:24};
var GTEX={'left side':'left $F(x)$','right side':'right $1-F(x)$','if and only if':'$P\\Leftrightarrow Q$','if … then':'$P\\Rightarrow Q$','both true':'$P\\land Q$','smaller square':'$n^2$','sum of both':'$n^2+(n+1)^2$','smaller number':'$n$','gap of the squares':'$(n+1)^2-n^2$',
  halves:[[/across: x$/,'across: $x$'],[/^x = /,'$x$ = ']],
  price:[[/λ$/,'$\\lambda$'],[/^λ = /,'$\\lambda$ = ']],
  rows:[[/^P and Q/,'$P$ and $Q$'],[/how often P/,'how often $P$'],[/^p = /,'$P$ in '],[/⇔ /,'$\\Leftrightarrow$ '],[/⇒ /,'$\\Rightarrow$ '],[/∧ /,'$\\land$ ']],
  squares:[[/n and n \+ 1; across: n$/,'$n$ and $n+1$; across: $n$']]};
function gtex(id,s){(GTEX[id]||[]).forEach(function(r){s=s.replace(r[0],function(m,g){return r[1].replace('$&',g||'');});});return s;}
function gname(n){return GTEX[n]||n;}
function cssv(n){return getComputedStyle(document.documentElement).getPropertyValue(n).trim()||'#888';}
function fmt4(v){return (Math.abs(v)<5e-5?'0':(+v.toFixed(2)).toString()).replace('-','−');}
function paintLeg(g){$$('.ig-leg [data-fn]',g).forEach(function(b){b.classList.toggle('on',b.dataset.fn===g._st.fn);});}
function initGraphs(root){
  $$('.igraph',root).forEach(function(g){
    if(g.dataset.ok)return;var spec=GRAPHS[g.dataset.g];if(!spec)return;g.dataset.ok='1';
    var names=Object.keys(spec.fns),leg=$('.ig-leg',g);
    if(!g._st||!g._st.fn||!spec.fns[g._st.fn])g._st={fn:names[0],x:spec.fns[names[0]].x0};
    leg.innerHTML=names.map(function(n){return '<button type="button" data-fn="'+n+'">'+n+'</button>';}).join('');
    paintLeg(g);
    leg.addEventListener('click',function(e){var b=e.target.closest('[data-fn]');if(!b)return;
      g._st.fn=b.dataset.fn;g._st.x=spec.fns[b.dataset.fn].x0;paintLeg(g);drawGraph(g);});
    var cv=$('canvas',g),drag=false;
    function setX(e){var r=cv.getBoundingClientRect(),F=spec.fns[g._st.fn],lim=F.xr,fx=(e.clientX-r.left-GPAD.l)/Math.max(1,r.width-GPAD.l-GPAD.r);
      var x=F.xr[0]+fx*(F.xr[1]-F.xr[0]);
      g._st.x=Math.max(lim[0],Math.min(lim[1],x));drawGraph(g);}
    cv.addEventListener('pointerdown',function(e){drag=true;try{cv.setPointerCapture(e.pointerId);}catch(_){}setX(e);});
    cv.addEventListener('pointermove',function(e){if(drag)setX(e);});
    ['pointerup','pointercancel','lostpointercapture'].forEach(function(ev){cv.addEventListener(ev,function(){drag=false;});});
    if(window.ResizeObserver)new ResizeObserver(function(){drawGraph(g);}).observe(cv);
    drawGraph(g);
  });
}
function redrawGraphs(root){$$('.igraph',root).forEach(drawGraph);}
function drawGraph(g){
  var spec=GRAPHS[g.dataset.g],cv=$('canvas',g);if(!spec||!cv||!g._st)return;
  var W=cv.clientWidth,H=cv.clientHeight;if(!W||!H)return;
  var dpr=window.devicePixelRatio||1;cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);
  var c=cv.getContext('2d');c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,W,H);
  var ink=cssv('--ink'),dim=cssv('--dim'),hair=cssv('--rule'),line='rgb('+cssv('--teal-rgb')+')',cop='rgb('+cssv('--mustard-rgb')+')',paper=cssv('--paper');
  var F=spec.fns[g._st.fn],pad=GPAD,face=cssv('--f-b')||'sans-serif',COL={teal:line,must:cop,dim:dim,vio:cssv('--qd')},st=F.step;
  var x0=g._st.x=+Math.max(F.xr[0],Math.min(F.xr[1],Math.round(g._st.x/st)*st)).toFixed(4);
  if(F.kind==='dots')x0=g._st.x=Math.max(F.xr[0]+1,Math.min(F.xr[1]-1,x0));
  var X=function(x){return pad.l+(x-F.xr[0])/(F.xr[1]-F.xr[0])*(W-pad.l-pad.r);},Y=function(y){return H-pad.b-(y-F.yr[0])/(F.yr[1]-F.yr[0])*(H-pad.t-pad.b);};
  function put(t,x,y,font,col){var s=font[1];do{c.font=font[0]+s+'px '+face;s-=0.5;}while(c.measureText(t).width>W-x-4&&s>9);c.fillStyle=col;c.fillText(t,x,y);}
  c.strokeStyle=hair;c.lineWidth=1;c.beginPath();F.ylab.forEach(function(v){c.moveTo(pad.l,Math.round(Y(v))+.5);c.lineTo(W-pad.r,Math.round(Y(v))+.5);});c.globalAlpha=.55;c.stroke();c.globalAlpha=1;
  c.strokeStyle=ink;c.beginPath();c.moveTo(X(x0),pad.t);c.lineTo(X(x0),H-pad.b);c.stroke();
  var names=F.kind==='dots'?F.names:F.curves.map(function(q){return [q[0],q[2]];});
  if(F.kind==='lines'){
    F.curves.forEach(function(q){c.strokeStyle=COL[q[2]];c.lineWidth=q[2]==='dim'?2:3;c.lineCap='round';c.lineJoin='round';c.setLineDash(q[2]==='dim'?[5,5]:[]);c.beginPath();
      for(var i=0;i<=240;i++){var x=F.xr[0]+i/240*(F.xr[1]-F.xr[0]);if(i)c.lineTo(X(x),Y(q[1](x)));else c.moveTo(X(x),Y(q[1](x)));}c.stroke();c.setLineDash([]);});
    F.curves.forEach(function(q){c.fillStyle=COL[q[2]];c.strokeStyle=paper;c.lineWidth=2;c.beginPath();c.arc(X(x0),Y(q[1](x0)),5,0,7);c.fill();c.stroke();});
  }else F.pts.forEach(function(p){var on=p[0]===x0;c.fillStyle=COL[p[2]];c.beginPath();c.arc(X(p[0]),Y(p[1]),on?4.5:F.xr[1]-F.xr[0]>120?2.2:3,0,7);c.fill();if(on){c.strokeStyle=ink;c.lineWidth=2;c.stroke();}});
  /* what the axes show, the bold read-out and the names of the curves stand above the plot, so that maths can be typeset */
  g._st.read=F.read(x0);
  var box=$('.ig-tex',g);if(!box){box=document.createElement('div');box.className='ig-tex';box.innerHTML='<div class="ig-hd"></div><div class="ig-rd"></div><div class="ig-nm"></div>';g.insertBefore(box,cv);}
  var html=[tx(gtex(g.dataset.g,spec.head)),tx(gtex(g.dataset.g,g._st.read)),names.map(function(n){return '<span><i style="background:'+COL[n[1]]+'"></i>'+tx(gname(n[0]))+'</span>';}).join('')];
  [].forEach.call(box.children,function(el,k){if(el._h!==html[k]){el._h=html[k];el.innerHTML=html[k];texify(el);}});
  c.font='11px '+face;c.fillStyle=dim;c.textAlign='center';
  F.ticks.forEach(function(t){c.fillText(fmt4(t),Math.min(X(t),W-12),H-8);});
  c.textAlign='right';F.ylab.forEach(function(v){c.fillText(fmt4(v),pad.l-5,Y(v)+4);});c.textAlign='left';
}
function drawTiles(c,F,spec,g,o){
  var n=g._st.x,rows=n-1,two=F.tiles==='two',cols=two?n:n-1,top=GPAD.t+6,room=o.H-GPAD.b-14-top,s=Math.min(30,Math.floor(Math.min(room/rows,(o.W-GPAD.l-GPAD.r-54)/cols))),
    x0=Math.round((o.W-s*cols)/2),i,j;
  for(i=0;i<rows;i++)for(j=0;j<(two?n:n-1);j++){var mine=j<n-1-i,on=mine||two;
    if(!on)continue;if(F.tiles==='first'&&i)c.globalAlpha=.16;
    c.fillStyle=mine?o.line:o.cop;c.fillRect(x0+j*s+1,top+i*s+1,s-2,s-2);c.globalAlpha=1;}
  c.font='bold 12px '+o.face;c.textAlign='right';c.fillStyle=o.ink;
  if(s>10)for(i=0;i<rows;i++)if(F.tiles!=='first'||!i)c.fillText(String(two?n:n-1-i),x0-8,top+i*s+s/2+4);
  c.textAlign='left';c.font='12px '+o.face;c.fillStyle=o.dim;c.fillText(spec.head,12,16);
  c.font='bold 13px '+o.face;c.fillStyle=o.ink;g._st.read=F.read(n);c.fillText(g._st.read,12,34);
  var y=o.H-GPAD.b-4;c.strokeStyle=o.hair;c.lineWidth=2;c.beginPath();c.moveTo(o.X(2),y);c.lineTo(o.X(10),y);c.stroke();
  c.fillStyle=o.ink;c.beginPath();c.arc(o.X(n),y,7,0,7);c.fill();
  c.font='11px '+o.face;c.fillStyle=o.dim;c.textAlign='center';c.fillText('n',18,o.H-4);F.ticks.forEach(function(t){c.fillText(String(t),o.X(t),o.H-4);});c.textAlign='left';}
new MutationObserver(function(){redrawGraphs(document);}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
if(window.matchMedia)window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change',function(){redrawGraphs(document);});

/* ---------- the column switch and the side view (desktop) ---------- */
var LAYKEY=KEY+'_lay';
function getLay(){try{return localStorage.getItem(LAYKEY)||'centre';}catch(_){return 'centre';}}
function setLay(v){try{localStorage.setItem(LAYKEY,v);}catch(_){}applyLay();}
function applyLay(){
  var v=getLay();
  document.body.classList.toggle('lay-left',v==='left');document.body.classList.toggle('lay-right',v==='right');
  $$('#laysw [data-lay]').forEach(function(b){b.classList.toggle('on',b.dataset.lay===v);});
  if(v!=='centre')buildSide();
  redock();paintNotesBtn();placeSide();
}
function placeSide(){
  var sd=$('#side');if(!sd)return;
  if(!sideOn()){sd.style.left=sd.style.right=sd.style.width='';return;}
  var m=$('main#app').getBoundingClientRect(),W=document.documentElement.clientWidth,rail=parseFloat(getComputedStyle(document.body).paddingLeft)||0;
  if(document.body.classList.contains('lay-left')){sd.style.left=Math.round(m.right+14)+'px';sd.style.right='14px';}
  else{sd.style.left=Math.round(rail+14)+'px';sd.style.right=Math.round(W-m.left+14)+'px';}
  sd.style.width='auto';
}
function paintNotesBtn(){var nb=$('#notesbtn');if(nb)nb.classList.toggle('on',sideOn()||document.body.classList.contains('side-sheet'));}
function buildSide(){
  if($('#side'))return;
  var a=document.createElement('aside');a.id='side';a.setAttribute('aria-label','Side view');
  a.innerHTML='<div class="sd-sec sd-pins"><div class="sd-h">Pinned</div><div id="side-pins"><p class="sd-empty">Long-press (or right-click) a table, a figure, an equation or a graph title to pin it here.</p></div></div>'+
    '<div class="sd-sec" id="notesbox"><div class="sd-h">Notes <small id="note-where"></small></div>'+
    '<div class="ntag" role="group" aria-label="Note tag"><button type="button" data-ntag="createday">Createday</button><button type="button" data-ntag="review">Review</button></div>'+
    '<textarea id="note-in" rows="3" placeholder="A note for this topic" aria-label="Note"></textarea>'+
    '<div class="nb-row"><button type="button" class="btn" id="note-new">New note</button><span class="nb-st" id="note-st"></span>'+
    '<button type="button" class="btn" id="note-copy">Copy as __DAYNAME___review.md</button></div>'+
    '<div class="nl-top"><b>Saved notes</b><select id="note-sort" aria-label="Sort the notes"><option value="new">Newest first</option><option value="old">Oldest first</option><option value="sec">By section</option></select><button type="button" class="btn" id="note-place" title="Show the place of each note">Place</button></div>'+
    '<div id="note-list"></div></div>';
  document.body.appendChild(a);
  if(NCUR&&NOTES[NCUR])$('#note-in').value=NOTES[NCUR].text;
  $('#note-sort').value=getSort();
  paintNotes();
}
document.addEventListener('click',function(e){
  var b=e.target.closest('#laysw [data-lay]');if(b){setLay(b.dataset.lay);return;}
  if(e.target.closest('#notesbtn')){
    if(wideOK()){setLay(getLay()==='centre'?'left':'centre');if(sideOn())setTimeout(function(){var t=$('#note-in');if(t)t.focus();},60);}
    else{buildSide();document.body.classList.toggle('side-sheet');paintNotes();}
    paintNotesBtn();return;}
  if(e.target.closest('#nav button')){document.body.classList.remove('side-sheet');paintNotesBtn();}
});
window.addEventListener('resize',function(){redock();paintNotesBtn();placeSide();});

/* ---------- formulas in a note: $..$ is drawn; what is not finished or not valid stays as text ---------- */
var TEXC={},MJP=null;
function mjLoad(){   /* 2 MB, so only when a note holds a formula */
  if(!MJP)MJP=new Promise(function(ok,no){
    window.MathJax={startup:{typeset:false},svg:{fontCache:'none'},options:{enableMenu:false,enableAssistiveMml:false}};
    var sc=document.createElement('script');sc.src='tex-svg.js';sc.onload=function(){window.MathJax.startup.promise.then(ok,no);};sc.onerror=function(){MJP=null;no();};document.head.appendChild(sc);});
  return MJP;}
var TEXRE=/\$([^$\n]+)\$/g;
function tx(s){   /* text with formulas -> html; a formula that is not drawn yet is marked and drawn by texify() */
  var out='',at=0,m;s=String(s||'');TEXRE.lastIndex=0;
  while((m=TEXRE.exec(s))){out+=esc(s.slice(at,m.index));at=TEXRE.lastIndex;var c=TEXC[m[1]];
    out+=c?'<span class="ntex">'+c+'</span>':c===0?esc(m[0]):'<span class="ntex" data-tex="'+esc(m[1])+'">'+esc(m[0])+'</span>';}
  return out+esc(s.slice(at));}
function texify(root){
  var els=root?$$('.ntex[data-tex]',root):[];if(!els.length)return;
  mjLoad().then(function(){els.forEach(function(el){
    var t=el.dataset.tex,put=function(){if(TEXC[t]){el.innerHTML=TEXC[t];}el.removeAttribute('data-tex');};
    if(t in TEXC){put();return;}
    window.MathJax.tex2svgPromise(t,{display:false}).then(function(n){var sv=n.querySelector('svg');
      TEXC[t]=sv&&!n.querySelector('[data-mml-node="merror"],[fill="red"]')?sv.outerHTML:0;put();}).catch(function(){TEXC[t]=0;put();});});}).catch(function(){});}
function preview(ta){   /* the live preview under a note field: only when the text holds a $ */
  var p=ta.nextElementSibling;if(!p||!p.matches('.nprev')){p=document.createElement('div');p.className='nprev';p.setAttribute('aria-label','Preview');ta.parentNode.insertBefore(p,ta.nextSibling);}
  p.innerHTML=ta.value.indexOf('$')>=0?tx(ta.value):'';texify(p);}
document.addEventListener('input',function(e){if(e.target.matches&&e.target.matches('[data-edef],#note-in'))preview(e.target);});

/* ---------- notes: Createday / Review, on the device and in the cloud (<CLOUD_PATH>/notes) ---------- */
var NKEY=KEY+'_notes',NOTES={},NCUR=null,NTAG='createday';
try{NOTES=JSON.parse(localStorage.getItem(NKEY)||'{}')||{};}catch(_){NOTES={};}
try{NTAG=localStorage.getItem(NKEY+'_tag')||'createday';}catch(_){}
var NOTES_URL=CLOUD_URL.replace(/universal\.json$/,'notes');
function secTitle(u){var h=$('.uh h3',u);if(!h)return '';var c=h.cloneNode(true);$$('small,.segs',c).forEach(function(x){x.parentNode.removeChild(x);});return txt(c);}
function secName(id){var u=document.getElementById(id);var t=u?secTitle(u):'';if(t)return t;var s2=SEC[id];return s2?(s2.title||s2.t||id):id;}
function noteCtx(){
  var u=$('.unit.open'),tu=u&&$('.tunit.open',u);
  return {sid:u?u.dataset.s:'',sec:u?secName(u.dataset.s):'',topic:tu?txt($('.th h4',tu)):''};}
/* the place of a note: the topic, the box at the top of the screen, how far down the topic, the page scroll */
function notePos(){
  var tu=$('.unit.open .tunit.open');if(!tu)return {y:Math.round(window.pageYOffset)};
  var line=topOff()+12,r=tu.getBoundingClientRect(),at='',els=$$('.wg.q:not(.twin),.note,.cue,.igraph,.ex,.fig,h5',tu);
  els.forEach(function(el){if(!el.offsetParent||el.closest('.wronglist'))return;if(el.getBoundingClientRect().top<=line+60)at=el.matches('.wg')?label(el).replace(/ \/ \d+/,''):el.matches('.note')?txt($('.nh',el)):el.matches('h5')?txt(el):pinTitle(el).split(' · ')[0];});
  return {t:+tu.dataset.t,at:shortT(at,60),f:+Math.max(0,Math.min(1,(line-r.top)/Math.max(1,r.height))).toFixed(4),y:Math.round(window.pageYOffset)};}
function goNote(n){
  if(!n||!n.sid)return;document.body.classList.remove('side-sheet');paintNotesBtn();
  var go=function(){var u=document.getElementById(n.sid);if(!u)return;
    $$('.unit.open').forEach(function(o){if(o!==u)toggle(o,false);});if(!u.classList.contains('open'))toggle(u,true);
    var tu=$('.tunit[data-t="'+((n.pos||{}).t||0)+'"]',u);if(!tu){smoothTo(u);return;}
    $$('.tunit.open',u).forEach(function(o){if(o!==tu)o.classList.remove('open');});tu.classList.add('open');syncOpenUI(tu);redrawGraphs(tu);
    setTimeout(function(){var r=tu.getBoundingClientRect();
      window.scrollTo({top:Math.max(0,r.top+window.pageYOffset+((n.pos||{}).f||0)*r.height-topOff()-12),behavior:'smooth'});},120);};
  var rd=$('#nav button[data-view="read"]');if(rd&&!$('#view-read').classList.contains('on'))rd.click();
  var mod=$('#part-'+(SEC[n.sid]||{}).part);if(mod&&!mod.classList.contains('open'))toggle(mod,true);
  setTimeout(go,60);}
function placeOn(){try{return localStorage.getItem(NKEY+'_place')!=='0';}catch(_){return true;}}
function noteTime(t){var d=new Date(t);return (t>=dayStart(0)?'':d.toLocaleDateString(undefined,{day:'numeric',month:'short'})+' ')+hhmm(t);}
function getSort(){try{return localStorage.getItem(NKEY+'_sort')||'new';}catch(_){return 'new';}}
document.addEventListener('change',function(e){if(e.target.id==='note-sort'){try{localStorage.setItem(NKEY+'_sort',e.target.value);}catch(_){}paintNotes();}});
/* terms: a tap puts the term and its definition into the notes */
var TERMS=__TERMS__;
function termId(k){return 'term-'+k.replace(/[^a-z0-9]+/g,'-');}
function markTerms(root){$$('b.term',root).forEach(function(b){var k=txt(b).toLowerCase();if(!TERMS[k])return;b.classList.add('tt');b.dataset.term=k;
  var n=NOTES[termId(k)];b.classList.toggle('in',!!(n&&!n.del));});}
function addTerm(k){
  var T=TERMS[k],id=termId(k),n=NOTES[id];if(!T)return;
  if(n&&!n.del){toast('Already in your notes: '+T[0]);return;}
  var c=noteCtx();
  NOTES[id]={id:id,tag:'term',term:T[0],def:T[1],text:T[0]+': '+T[1],sid:c.sid,sec:c.sec,topic:c.topic,pos:notePos(),day:'__DAYLABEL__',t:Date.now(),u:Date.now()};
  saveNotesLocal();pushNote(id);paintNotes();toast('Added to your notes: '+T[0]);}
function setDef(id,v){var n=NOTES[id];if(!n)return;v=String(v||'').trim()||origDef(n);n.def=v;n.text=n.term+': '+v;n.u=Date.now();saveNotesLocal();pushNote(id);}
function origDef(n){var T=TERMS[n.term.toLowerCase()];return T?T[1]:n.def;}
var EDEF=null;
function editDef(id){EDEF=id;paintNotes();var ta=$('#note-list [data-edef]');if(ta){preview(ta);ta.focus();ta.setSelectionRange(ta.value.length,ta.value.length);}}
document.addEventListener('dblclick',function(e){var d=e.target.closest('.ndef');if(d){e.preventDefault();editDef(d.closest('[data-nid]').dataset.nid);}});
document.addEventListener('focusout',function(e){if(e.target.matches&&e.target.matches('[data-edef]')){var id=e.target.dataset.edef;setDef(id,e.target.value);EDEF=null;setTimeout(paintNotes,0);}});
document.addEventListener('keydown',function(e){if(e.target.matches&&e.target.matches('[data-edef]')&&(e.key==='Escape'||(e.key==='Enter'&&!e.shiftKey))){e.preventDefault();e.target.blur();}});
function setNoteSt(t){var el=$('#note-st');if(el)el.textContent=t;}
function saveNotesLocal(){try{localStorage.setItem(NKEY,JSON.stringify(NOTES));}catch(_){}}
var npT={};
function pushNote(id){
  clearTimeout(npT[id]);
  npT[id]=setTimeout(function(){
    var n=NOTES[id];if(!n)return;
    if(navigator.onLine===false){setNoteSt('saved on this device');return;}
    setNoteSt('saving…');
    fetch(NOTES_URL+'/'+id+'.json',{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(n)})
      .then(function(r){setNoteSt(r.ok?'saved to the cloud':'saved on this device');})
      .catch(function(){setNoteSt('saved on this device');});
  },700);
}
function pullNotes(){
  if(navigator.onLine===false)return;
  fetch(NOTES_URL+'.json').then(function(r){return r.ok?r.json():null;}).then(function(rem){
    rem=rem&&typeof rem==='object'?rem:{};var ch=false;
    Object.keys(rem).forEach(function(id){var r=rem[id];if(!r||typeof r!=='object')return;var l=NOTES[id];
      if(!l||(r.u||0)>(l.u||0)){NOTES[id]=r;ch=true;}});
    Object.keys(NOTES).forEach(function(id){if(!rem[id])pushNote(id);});
    if(ch){saveNotesLocal();if(NCUR&&NOTES[NCUR]&&NOTES[NCUR].del)NCUR=null;paintNotes();}
  }).catch(function(){});
}
function liveNotes(){return Object.keys(NOTES).map(function(k){return NOTES[k];}).filter(function(n){return n&&!n.del&&n.text&&n.text.trim();})
  .sort(function(a,b){return a.t-b.t;});}
function syncInputs(v,from){var a=$('#note-in'),b=$('#ns-in');if(a&&a!==from&&a.value!==v)a.value=v;if(b&&b!==from&&b.value!==v)b.value=v;if(a)preview(a);}
function writeNote(text,from){
  text=String(text||'');
  if(!NCUR||!NOTES[NCUR]){
    if(!text.trim())return;
    var c=noteCtx(),id='n'+Date.now().toString(36)+Math.random().toString(36).slice(2,5);
    NOTES[id]={id:id,tag:NTAG,text:text,sid:c.sid,sec:c.sec,topic:c.topic,pos:notePos(),day:'__DAYLABEL__',t:Date.now(),u:Date.now()};NCUR=id;
  }else{var n=NOTES[NCUR];n.text=text;n.u=Date.now();n.del=text.trim()?0:1;}
  var cur=NCUR;saveNotesLocal();pushNote(cur);
  if(NOTES[cur].del)NCUR=null;
  syncInputs(text,from);paintNotes();
}
function newNote(){NCUR=null;syncInputs('');paintNotes();}
function setTag(t){
  NTAG=t;try{localStorage.setItem(NKEY+'_tag',t);}catch(_){}
  if(NCUR&&NOTES[NCUR]){NOTES[NCUR].tag=t;NOTES[NCUR].u=Date.now();saveNotesLocal();pushNote(NCUR);}
  paintNotes();}
function delNote(id){var n=NOTES[id];if(!n)return;n.del=1;n.text='';n.u=Date.now();saveNotesLocal();pushNote(id);
  if(NCUR===id){NCUR=null;syncInputs('');}paintNotes();}
function editNote(id){var n=NOTES[id];if(!n||n.tag==='term')return;NCUR=id;NTAG=n.tag;syncInputs(n.text);paintNotes();}
function tagName(t){return t==='review'?'Review':t==='term'?'Term':'Createday';}
function paintNotes(){
  $$('[data-ntag]').forEach(function(b){b.classList.toggle('on',b.dataset.ntag===NTAG);});
  $$('b.term.tt').forEach(function(b){var n=NOTES[termId(b.dataset.term)];b.classList.toggle('in',!!(n&&!n.del));});
  var notes=liveNotes(),list=$('#note-list'),sort=getSort();
  /* never repaint the list under a definition that is being typed */
  if(list&&!(document.activeElement&&document.activeElement.matches('#note-list [data-edef]'))){
    var order=Object.keys(SEC),groups={};
    var item=function(n){var p=n.pos||{},place=[sort==='sec'?'':n.sid?secName(n.sid):'',n.topic,p.at].filter(Boolean).join(' · ');
      var body=n.tag==='term'?'<p><b>'+esc(n.term)+'</b></p>'+(EDEF===n.id?'<textarea data-edef="'+n.id+'" aria-label="Definition">'+esc(n.def)+'</textarea>':
          '<p class="ndef" title="Double-click to edit">'+tx(n.def)+'</p>'):'<p>'+tx(n.text)+'</p>';
      return '<div class="nitem'+(n.id===NCUR?' cur':'')+'" data-nid="'+n.id+'"><div class="nx">'+body+'</div>'+
        '<div class="nmeta"><span class="nt '+n.tag+'">'+tagName(n.tag)+'</span><time>'+noteTime(n.t)+'</time>'+
        (place?'<button type="button" class="npos" data-npos="'+n.id+'" title="'+esc(place)+'">'+esc(place)+'</button>':'')+'<span class="gap"></span>'+
        (n.tag==='term'&&n.def!==origDef(n)?'<button type="button" class="nreset" data-nreset="'+n.id+'" aria-label="Reset the definition" title="Reset the definition">↺</button>':'')+
        '<button type="button" class="ndel" data-ndel="'+n.id+'" aria-label="Delete note" title="Delete">✕</button></div></div>';};
    list.classList.toggle('noplace',!placeOn());var pb=$('#note-place');if(pb){pb.classList.toggle('on',placeOn());pb.setAttribute('aria-pressed',placeOn()?'true':'false');}
    if(sort==='sec'){
      notes.forEach(function(n){var k=order.indexOf(n.sid)>=0?n.sid:'';(groups[k]=groups[k]||[]).push(n);});
      list.innerHTML=order.concat(['']).filter(function(k){return groups[k];}).map(function(k){
        return '<div class="nl-g">'+esc(k?secName(k):'Whole day')+'</div>'+groups[k].map(item).join('');}).join('');
    }else list.innerHTML=(sort==='new'?notes.slice().reverse():notes).map(item).join('');
    if(!notes.length)list.innerHTML='<p class="sd-empty">No notes yet.</p>';
    texify(list);
  }
  var chips=$('#ns-chips');
  if(chips){var sid=noteCtx().sid,mine=notes.filter(function(n){return n.sid===sid;}).reverse();
    chips.innerHTML=mine.map(function(n){return '<button type="button" class="chip '+n.tag+(n.id===NCUR?' cur':'')+'" data-nid="'+n.id+'"><b>'+
      (n.tag==='review'?'R':n.tag==='term'?'T':'C')+'</b>'+tx(n.text)+'</button>';}).join('')||'<span class="ns-empty">No notes for this reading yet</span>';texify(chips);}
}
function reviewDraft(){
  var order=Object.keys(SEC),notes=liveNotes(),out=['# __BRAND__ review (from the reader notes)',''];
  var line=function(n){return '+'+n.tag+': '+n.text.replace(/\s*\n\s*/g,' ').trim()+(n.topic?' (topic: '+n.topic+')':'');};
  order.forEach(function(id,i){out.push('#'+(i+1)+' '+secName(id));
    notes.filter(function(n){return n.sid===id;}).forEach(function(n){out.push(line(n));});out.push('');});
  var rest=notes.filter(function(n){return order.indexOf(n.sid)<0;});
  if(rest.length){out.push('# Whole day');rest.forEach(function(n){out.push(line(n));});out.push('');}
  return out.join('\n');
}
function copyDraft(){
  var t=reviewDraft();
  var fallback=function(){var box=$('#notesbox');if(!box)return;var ta=$('#note-draft',box);
    if(!ta){ta=document.createElement('textarea');ta.id='note-draft';ta.readOnly=true;ta.style.cssText='width:100%;min-height:10rem;margin-top:.5rem;font-size:16px';box.appendChild(ta);}
    ta.value=t;ta.focus();ta.select();toast('Select all and copy');};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){toast('Copied as __DAYNAME___review.md');},fallback);
  else fallback();
}
document.addEventListener('input',function(e){if(e.target.id==='note-in'||e.target.id==='ns-in')writeNote(e.target.value,e.target);});
document.addEventListener('keydown',function(e){
  if(e.target.id==='ns-in'&&e.key==='Enter'){e.preventDefault();newNote();e.target.blur();}
  if(e.target.id==='note-in'&&e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();newNote();}
});
document.addEventListener('click',function(e){
  var t=e.target.closest('[data-ntag]');if(t){setTag(t.dataset.ntag);return;}
  var tm=e.target.closest('b.term.tt');if(tm){addTerm(tm.dataset.term);return;}
  var np=e.target.closest('[data-npos]');if(np){goNote(NOTES[np.dataset.npos]);return;}
  var nr=e.target.closest('[data-nreset]');if(nr){var rn=NOTES[nr.dataset.nreset];setDef(rn.id,origDef(rn));paintNotes();return;}
  if(e.target.closest('[data-edef]'))return;
  var d=e.target.closest('[data-ndel]');if(d){delNote(d.dataset.ndel);return;}
  var n=e.target.closest('[data-nid]');if(n){if((NOTES[n.dataset.nid]||{}).tag==='term'){if(n.closest('#nstrip'))toast(NOTES[n.dataset.nid].text);return;}editNote(n.dataset.nid);var inp=n.closest('#nstrip')?$('#ns-in'):$('#note-in');if(inp)inp.focus();return;}
  if(e.target.closest('#note-new')){newNote();var ta=$('#note-in');if(ta)ta.focus();return;}
  if(e.target.closest('#note-copy')){copyDraft();return;}
  if(e.target.closest('#note-place')){try{localStorage.setItem(NKEY+'_place',placeOn()?'0':'1');}catch(_){}paintNotes();return;}
});

/* ---------- the phone: a notes strip while a Reading topic is open ---------- */
function buildStrip(){
  if($('#nstrip'))return;var d=document.createElement('div');d.id='nstrip';
  d.innerHTML='<div class="ns-row"><div class="ntag" role="group" aria-label="Note tag"><button type="button" data-ntag="createday">Createday</button>'+
    '<button type="button" data-ntag="review">Review</button></div><input id="ns-in" type="text" enterkeyhint="done" autocomplete="off" placeholder="Note" aria-label="Note"></div>'+
    '<div class="ns-chips" id="ns-chips"></div>';
  document.body.appendChild(d);paintNotes();
}
function stripWanted(){
  if(wideOK())return false;var v=$('#view-read');if(!v||!v.classList.contains('on'))return false;
  if(document.body.classList.contains('side-sheet'))return false;
  var u=$('.unit.open'),tu=u&&$('.tunit.open',u);if(!tu)return false;
  return !/^(Practice|GATE answer key)$/i.test(txt($('.th h4',tu)));
}
var stripOn=null,stripSid=null;
function checkStrip(){
  var w=stripWanted(),c=noteCtx();
  var ns=$('#nstrip'),tb=document.getElementById('top');
  if(ns&&tb&&w){var th=tb.offsetHeight;if(ns.style.top!==th+'px'){ns.style.top=th+'px';$('main#app').style.paddingTop=w?'calc(12.5vh + '+(th-tb.getBoundingClientRect().top)+'px - var(--toph) + .4rem)':'';}}
  if(w!==stripOn){stripOn=w;document.body.classList.toggle('strip',w);if(!w)$('main#app').style.paddingTop='';else if(ns)ns.style.top='';paintNotes();checkStrip();return;}
  else if(w&&c.sid!==stripSid)paintNotes();
  stripSid=c.sid;
  var wh=$('#note-where');if(wh)wh.textContent=c.sec?c.sec+(c.topic?' · '+c.topic:''):'';
}

/* ---------- the study timer (top bar) and its sessions (shared cloud path gate_sessions) ---------- */
var TKEY='gate_timer_run',SKEY='gate_sessions_local',SESS_URL=CLOUD_URL.replace(/[^\/]+\/universal\.json$/,'gate_sessions');
/* the running timer is one for all devices: gate_timer_run = {s: start or 0, day, u: time of the last change}; the newer change wins */
var RUN_URL=CLOUD_URL.replace(/[^\/]+\/universal\.json$/,'gate_timer_run.json'),RKEY='gate_timer_sync';
function runInfo(){try{return JSON.parse(localStorage.getItem(RKEY)||'null');}catch(_){return null;}}
function setRun(s,day,u){try{if(s)localStorage.setItem(TKEY,String(s));else localStorage.removeItem(TKEY);localStorage.setItem(RKEY,JSON.stringify({s:s||0,day:day||'',u:u}));}catch(_){}}
function sessId(s){return 's'+(+s).toString(36);}
function pushRun(){var r=runInfo();if(!r||navigator.onLine===false)return;
  fetch(RUN_URL,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(r),keepalive:true}).catch(function(){});}
function runNow(){   /* what this device knows; an older day page on the same device changes only the start time */
  var s=tRun(),r=runInfo();
  if(r&&r.s!==s){setRun(s,'__DAYLABEL__',Date.now());r=runInfo();}
  else if(!r&&s){setRun(s,'__DAYLABEL__',s);r=runInfo();}
  return r;}
function pullRun(){
  if(navigator.onLine===false)return Promise.resolve();
  return fetch(RUN_URL,{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(rem){
    var me=runNow(),o=sessions();
    if(rem&&typeof rem==='object'&&rem.u>(me?me.u:0)){
      var s=rem.s&&!o[sessId(rem.s)]?+rem.s:0;      /* a run with a saved session is over */
      if(me&&me.s&&me.s!==rem.s&&!o[sessId(me.s)]){  /* a second run was started elsewhere: keep the time until then */
        var e=rem.s>me.s?rem.s:rem.u;if(e-me.s>=5000){o[sessId(me.s)]={s:me.s,e:e,day:me.day||'__DAYLABEL__'};saveSessions(o);pushSession(sessId(me.s),o[sessId(me.s)]);}}
      setRun(s,rem.day,rem.u);paintTimer();paintSessions();
    }else if(me&&(!rem||me.u>(rem.u||0)))pushRun();
  }).catch(function(){});}
var lastSync=0;
function syncTime(force){if(!force&&Date.now()-lastSync<1500)return;lastSync=Date.now();pullSessions().then(pullRun);}
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible')syncTime();});
window.addEventListener('focus',function(){syncTime();});
setInterval(function(){if(document.visibilityState==='visible')syncTime();},3e4);
function tRun(){try{return +localStorage.getItem(TKEY)||0;}catch(_){return 0;}}
function sessions(){try{return JSON.parse(localStorage.getItem(SKEY)||'{}')||{};}catch(_){return {};}}
function saveSessions(o){try{localStorage.setItem(SKEY,JSON.stringify(o));}catch(_){}}
function clock(ms){var s=Math.max(0,Math.floor(ms/1000)),h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;
  return (h?h+':'+(m<10?'0':''):'')+m+':'+(x<10?'0':'')+x;}
function hmin(ms){var m=Math.round(ms/60000),h=Math.floor(m/60);return h?h+' h '+(m%60<10?'0':'')+(m%60)+' min':m+' min';}
function hhmm(t){var d=new Date(t);return (d.getHours()<10?'0':'')+d.getHours()+':'+(d.getMinutes()<10?'0':'')+d.getMinutes();}
function dayStart(off){var d=new Date();d.setHours(0,0,0,0);d.setDate(d.getDate()+off);return d.getTime();}
function dayList(t0){
  var t1=t0+864e5,o=sessions(),list=[];
  Object.keys(o).forEach(function(k){var v=o[k];if(v&&v.s&&v.e>t0&&v.s<t1)list.push(v);});
  var run=tRun();if(run&&Date.now()>t0&&run<t1)list.push({s:run,e:Date.now(),day:(runInfo()||{}).day||'__DAYLABEL__',live:1});
  return list.sort(function(a,b){return a.s-b.s;});
}
function dayTotal(t0){var t1=t0+864e5;return dayList(t0).reduce(function(a,v){return a+Math.max(0,Math.min(v.e,t1)-Math.max(v.s,t0));},0);}
function pushSession(id,v){if(navigator.onLine===false)return;
  fetch(SESS_URL+'/'+id+'.json',{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(v)}).catch(function(){});}
function pullSessions(){
  if(navigator.onLine===false)return Promise.resolve();
  return fetch(SESS_URL+'.json',{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(rem){
    rem=rem&&typeof rem==='object'?rem:{};var o=sessions(),ch=false;
    Object.keys(rem).forEach(function(k){var a=rem[k],b=o[k];if(a&&a.s&&(!b||a.s!==b.s||a.e!==b.e)){o[k]=a;ch=true;}});
    Object.keys(o).forEach(function(k){if(!rem[k])pushSession(k,o[k]);});
    if(ch){saveSessions(o);paintSessions();paintTimer();}
  }).catch(function(){});
}
function buildTimer(){
  if($('#gtimer'))return;
  var d=document.createElement('div');d.id='gtimer';d.setAttribute('role','dialog');d.setAttribute('aria-label','Study timer');
  d.innerHTML='<div class="gt-h"><b>Study timer</b><button type="button" id="gt-x" aria-label="Close timer">✕</button></div>'+
    '<div class="gt-b"><div class="gt-t" id="gt-t">0:00</div><button type="button" class="btn primary gt-go" id="gt-go">Start</button><div class="gt-day" id="gt-day"></div></div>';
  document.body.appendChild(d);
  var dr=null,h=$('.gt-h',d);
  h.addEventListener('pointerdown',function(e){if(e.target.closest('button')||window.innerWidth<=640)return;var r=d.getBoundingClientRect();
    dr={x:e.clientX,y:e.clientY,l:r.left,t:r.top,id:e.pointerId};try{h.setPointerCapture(e.pointerId);}catch(_){}});
  h.addEventListener('pointermove',function(e){if(!dr||e.pointerId!==dr.id)return;d.style.right='auto';
    d.style.left=Math.max(0,Math.min(window.innerWidth-80,dr.l+e.clientX-dr.x))+'px';
    d.style.top=Math.max(0,Math.min(window.innerHeight-40,dr.t+e.clientY-dr.y))+'px';});
  ['pointerup','pointercancel'].forEach(function(ev){h.addEventListener(ev,function(){dr=null;});});
}
function timerStart(){var t=Date.now();setRun(t,'__DAYLABEL__',t);pushRun();paintTimer();paintSessions();}
function timerStop(){
  var s0=tRun();if(!s0)return;var e=Date.now(),from=(runInfo()||{}).day||'__DAYLABEL__';setRun(0,'__DAYLABEL__',e);pushRun();
  if(e-s0>=5000){var id=sessId(s0),o=sessions();o[id]={s:s0,e:e,day:from};saveSessions(o);pushSession(id,o[id]);
    toast('Session saved: '+hmin(e-s0));}
  paintTimer();paintSessions();
}
function paintTimer(){
  var run=tRun(),b=$('#timerbtn');
  if(b){b.classList.toggle('run',!!run);$('#timert').textContent=run?clock(Date.now()-run):'';}
  var p=$('#gtimer');if(!p)return;
  $('#gt-t').textContent=clock(run?Date.now()-run:0);
  var go=$('#gt-go');go.textContent=run?'Stop':'Start';go.classList.toggle('stop',!!run);
  $('#gt-day').textContent='Today: '+hmin(dayTotal(dayStart(0)));
}
document.addEventListener('click',function(e){
  if(e.target.closest('#timerbtn')){buildTimer();$('#gtimer').classList.toggle('show');paintTimer();syncTime(true);return;}
  if(e.target.closest('#gt-x')){$('#gtimer').classList.remove('show');return;}
  if(e.target.closest('#gt-go')){if(tRun())timerStop();else timerStart();return;}
  var sd=e.target.closest('[data-sday]');if(sd){SDAY+=+sd.dataset.sday;if(SDAY>0)SDAY=0;paintSessions(true);return;}
  if(e.target.closest('#nav [data-view="settings"]'))setTimeout(function(){syncTime(true);paintSessions(true);},60);
});
var SDAY=0;
function paintSessions(scroll){
  var cal=$('#sess-cal');if(!cal)return;
  var t0=dayStart(SDAY),t1=t0+864e5,list=dayList(t0),tot=dayTotal(t0);
  $('#sess-date').textContent=new Date(t0).toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'})+(SDAY===0?' · today':'');
  $('#sess-sum').textContent=list.length?'Total '+hmin(tot)+' in '+list.length+(list.length===1?' session':' sessions'):'No sessions on this day';
  var REM=3,h='<div class="sess-grid">';
  for(var k=0;k<24;k++)h+='<div class="sess-hr" style="top:'+(k*REM)+'rem"><span>'+(k<10?'0':'')+k+':00</span></div>';
  list.forEach(function(v){var a=Math.max(v.s,t0),b=Math.min(v.e,t1);
    h+='<div class="sess-ev'+(v.live?' live':'')+'" style="top:'+((a-t0)/36e5*REM).toFixed(3)+'rem;height:'+Math.max(1.1,(b-a)/36e5*REM).toFixed(3)+'rem">'+
      hhmm(v.s)+'–'+(v.live?'now':hhmm(v.e))+' · '+esc(v.day||'')+' · '+hmin(v.e-v.s)+'</div>';});
  if(SDAY===0)h+='<div class="sess-now" style="top:'+((Date.now()-t0)/36e5*REM).toFixed(3)+'rem"></div>';
  cal.innerHTML=h+'</div>';
  if(scroll){var first=list.length?(Math.max(list[0].s,t0)-t0)/36e5:7;var px=parseFloat(getComputedStyle(document.documentElement).fontSize)||16;
    cal.scrollTop=Math.max(0,(first-1)*REM*px);}
}

/* ---------- progress against time: a point each time a topic is finished; Settings draws it with a forecast ---------- */
var PKEY=KEY+'_prog',AKEY=KEY+'_act',PROG={},ACT=0,PROG_URL=CLOUD_URL.replace(/universal\.json$/,'progress'),lastTouch=Date.now();
try{PROG=JSON.parse(localStorage.getItem(PKEY)||'{}')||{};ACT=+localStorage.getItem(AKEY)||0;}catch(_){}
['pointerdown','keydown','scroll','pointermove'].forEach(function(ev){window.addEventListener(ev,function(){lastTouch=Date.now();},{passive:true,capture:true});});
/* reading time: the page is visible and was used in the last two minutes, or the study timer runs */
setInterval(function(){if(document.visibilityState!=='visible')return;if(!tRun()&&Date.now()-lastTouch>12e4)return;
  ACT+=5000;try{localStorage.setItem(AKEY,String(ACT));}catch(_){}},5000);
function progList(){return Object.keys(PROG).map(function(k){return PROG[k];}).filter(function(p){return p&&p.t;}).sort(function(a,b){return a.t-b.t;});}
function saveProg(){try{localStorage.setItem(PKEY,JSON.stringify(PROG));}catch(_){}}
function pushProg(p){if(navigator.onLine===false)return;
  fetch(PROG_URL+'/'+p.id+'.json',{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(p)}).catch(function(){});}
function noteProgress(){
  var l=progList(),last=l.length?l[l.length-1].n:0;if(DONE_N===last)return;
  if(DONE_N<last&&!l.length)return;
  var p={id:'p'+Date.now().toString(36)+Math.random().toString(36).slice(2,4),t:Date.now(),n:DONE_N,of:DONE_TOT,d:ACT,day:'__DAYLABEL__'};
  PROG[p.id]=p;ACT=0;try{localStorage.setItem(AKEY,'0');}catch(_){}saveProg();pushProg(p);paintProg();}
function pullProg(){
  if(navigator.onLine===false)return;
  fetch(PROG_URL+'.json').then(function(r){return r.ok?r.json():null;}).then(function(rem){
    rem=rem&&typeof rem==='object'?rem:{};var ch=false;
    Object.keys(rem).forEach(function(k){if(!PROG[k]&&rem[k]&&rem[k].t){PROG[k]=rem[k];ch=true;}});
    Object.keys(PROG).forEach(function(k){if(!rem[k])pushProg(PROG[k]);});
    if(ch){saveProg();paintProg();}
  }).catch(function(){});}
/* points (minutes of reading, topics done) and the least-squares line through them */
function progFit(){
  var x=0,pts=[{x:0,y:0}];progList().forEach(function(p){x+=(p.d||0)/6e4;pts.push({x:x,y:p.n,t:p.t});});
  var tot=DONE_TOT||1,now=x+ACT/6e4,last=pts[pts.length-1],n=pts.length,mx=0,my=0,sxy=0,sxx=0;
  pts.forEach(function(p){mx+=p.x/n;my+=p.y/n;});pts.forEach(function(p){sxy+=(p.x-mx)*(p.y-my);sxx+=(p.x-mx)*(p.x-mx);});
  var m=sxx>0?sxy/sxx:0,b=my-m*mx,end=null;
  if(n>2&&m>0&&last.y<tot)end=Math.max((tot-b)/m,now);
  return {pts:pts,tot:tot,now:now,last:last,end:end,m:m,b:b};}
function niceStep(v){var p=Math.pow(10,Math.floor(Math.log10(v))),r=v/p;return (r<=1?1:r<=2?2:r<=5?5:10)*p;}
function paintProg(){
  var box=$('#prog-plot');if(!box)return;var F=progFit(),line=$('#prog-line');
  if(F.last.y>=F.tot)line.innerHTML='<b>All '+F.tot+' topics are done</b> after '+hmin(F.last.x*6e4)+' of reading.';
  else if(F.end!=null)line.innerHTML='<b>About '+hmin((F.end-F.now)*6e4)+' of reading left.</b> '+F.last.y+' of '+F.tot+' topics done in '+hmin(F.last.x*6e4)+'.';
  else line.innerHTML=F.last.y+' of '+F.tot+' topics done. The forecast starts after two topics.';
  var W=Math.max(280,Math.min(620,box.clientWidth||320)),H=210,L=30,R=16,T=16,B=30,xm=Math.max(F.end||0,F.now,F.last.x,10),st=niceStep(xm/4);
  xm=Math.ceil(xm/st-1e-9)*st;
  var X=function(v){return L+v/xm*(W-L-R);},Y=function(v){return H-B-v/F.tot*(H-T-B);},h='';
  [0,Math.round(F.tot/2),F.tot].forEach(function(v){h+='<path class="gl" d="M'+L+' '+Y(v).toFixed(1)+'H'+(W-R)+'"/><text x="'+(L-6)+'" y="'+(Y(v)+4).toFixed(1)+'" text-anchor="end">'+v+'</text>';});
  h+='<path class="ax" d="M'+L+' '+Y(0)+'H'+(W-R)+'"/>';
  for(var v=0;v<=xm+1e-9;v+=st){var lastT=v+st>xm+1e-9;h+='<text x="'+(lastT?W-4:X(v)).toFixed(1)+'" y="'+(H-12)+'" text-anchor="'+(lastT?'end':'middle')+'">'+(+v.toFixed(1))+(lastT?' min':'')+'</text>';}
  if(F.end!=null)h+='<path class="f" d="M'+X(F.last.x).toFixed(1)+' '+Y(F.last.y).toFixed(1)+'L'+X(F.end).toFixed(1)+' '+Y(F.tot).toFixed(1)+'"/><circle class="pf" cx="'+X(F.end).toFixed(1)+'" cy="'+Y(F.tot).toFixed(1)+'" r="5"/>';
  h+='<path class="m" d="'+F.pts.map(function(p,i){return (i?'L':'M')+X(p.x).toFixed(1)+' '+Y(p.y).toFixed(1);}).join('')+'"/>';
  F.pts.forEach(function(p,i){if(i)h+='<circle class="pt" cx="'+X(p.x).toFixed(1)+'" cy="'+Y(p.y).toFixed(1)+'" r="4.5"/>';});
  box.innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="Topics done against minutes of reading">'+h+'<path class="xh" d=""/></svg><div class="prog-tip" hidden></div>';
  var all=F.pts.slice(1);if(F.end!=null)all=all.concat([{x:F.end,y:F.tot,f:1}]);
  var tip=$('.prog-tip',box),xh=$('.xh',box),svg=$('svg',box);
  var show=function(e){if(!all.length)return;var r=svg.getBoundingClientRect(),k=W/r.width,mx2=(e.clientX-r.left)*k,bst=all[0];
    all.forEach(function(p){if(Math.abs(X(p.x)-mx2)<Math.abs(X(bst.x)-mx2))bst=p;});
    xh.setAttribute('d','M'+X(bst.x).toFixed(1)+' '+T+'V'+(H-B));tip.hidden=false;tip.textContent=(bst.f?'Forecast: all '+F.tot+' topics':bst.y+' topics')+' at '+hmin(bst.x*6e4);
    var half=tip.offsetWidth/2,px=X(bst.x)/k;tip.style.left=Math.max(half+2,Math.min(r.width-half-2,px))+'px';tip.style.top=Math.max(34,Y(bst.y)/k)+'px';};
  svg.addEventListener('pointermove',show);svg.addEventListener('pointerdown',show);svg.addEventListener('pointerleave',function(){tip.hidden=true;xh.setAttribute('d','');});
  $('#prog-table').innerHTML='<div class="tblwrap"><table class="ref"><thead><tr><th>Topics done</th><th>Reading time</th><th>Clock</th></tr></thead><tbody>'+
    F.pts.slice(1).map(function(p){return '<tr><td>'+p.y+'</td><td>'+hmin(p.x*6e4)+'</td><td>'+hhmm(p.t)+'</td></tr>';}).join('')+'</tbody></table></div>';}
document.addEventListener('click',function(e){if(e.target.closest('#nav [data-view="settings"]'))setTimeout(function(){pullProg();paintProg();},80);});
window.addEventListener('resize',paintProg);

/* ---------- SQL runs in the page: each Run starts from fresh copies of the box's tables ---------- */
var SQLP=null;
function sqlLoad(){if(!SQLP)SQLP=new Promise(function(ok,no){
  var sc=document.createElement('script');sc.src='sql-asm.js';sc.onload=function(){window.initSqlJs().then(ok,no);};sc.onerror=function(){SQLP=null;no(new Error('SQL could not load. Check the connection and tap Run again.'));};document.head.appendChild(sc);});
  return SQLP;}
function sqlTable(r,max){var n=r.values.length;return '<div class="tblwrap"><table class="ref matrix"><thead><tr>'+r.columns.map(function(c){return '<th>'+esc(c)+'</th>';}).join('')+'</tr></thead><tbody>'+
  r.values.slice(0,max).map(function(v){return '<tr>'+v.map(function(x){return '<td>'+(x===null?'<i>null</i>':esc(String(x)))+'</td>';}).join('')+'</tr>';}).join('')+'</tbody></table></div><p class="sqln">'+n+(n===1?' row':' rows')+(n>max?', the first '+max+' are shown':'')+'</p>';}
function runSql(ex,btn){
  var src=$('script.src',ex).textContent.replace(/<\\\//g,'</'),out=$('.out',ex),T=JSON.parse(ex.dataset.db);
  out.hidden=false;out.className='out';if(!window.initSqlJs)out.textContent='Loading SQL…';btn.disabled=true;
  sqlLoad().then(function(SQL){btn.disabled=false;var db=new SQL.Database();
    try{T.forEach(function(t){db.run('CREATE TABLE "'+t.name+'" ('+t.cols.map(function(c){return '"'+c+'"';}).join(',')+')');
        t.rows.forEach(function(r){db.run('INSERT INTO "'+t.name+'" VALUES ('+r.map(function(){return '?';}).join(',')+')',r);});});
      var res=[],st;for(st of db.iterateStatements(src)){var cols=st.getColumnNames(),v=[];while(st.step())v.push(st.get());if(cols.length)res.push({columns:cols,values:v});}
      out.classList.add('sqlout');out.innerHTML=res.length?res.map(function(r){return sqlTable(r,100);}).join(''):'(no result table)';
    }catch(e){out.className='out err';out.textContent=String(e&&e.message||e);}
    db.close();
  }).catch(function(e){btn.disabled=false;out.className='out err';out.textContent=String(e&&e.message||e);});}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.ex[data-db] [data-run]');if(!b)return;e.stopPropagation();e.preventDefault();runSql(b.closest('.ex'),b);},true);
var SQK=/^(?:select|from|where|and|or|not|in|exists|all|any|some|as|group|by|having|order|asc|desc|distinct|union|intersect|except|join|inner|left|right|full|outer|natural|on|using|is|null|like|between|case|when|then|else|end|limit|offset|with|insert|into|values|update|set|delete|create|table|cross)$/i;
function sqlHl(v){return v.replace(/(--[^\n]*)|('(?:''|[^'])*'?)|(\b\d[\d.]*)|([A-Za-z_]\w*)|([\s\S])/g,function(m,c,s,n,w){
  return c||s||n?'<span class="'+(c?'c1':s?'s1':'mi')+'">'+esc(m)+'</span>':w&&SQK.test(w)?'<span class="k">'+w+'</span>':esc(m);});}

/* ---------- the tables of an SQL box can be changed: cells, names, rows, columns, new tables. They are kept on the device; Reset brings the printed ones back ---------- */
var TBKEY=KEY+'_tabs',TABS={};try{TABS=JSON.parse(localStorage.getItem(TBKEY)||'{}')||{};}catch(_){}
function saveTabs(ex,T){var id=ex.dataset.py;if(T){TABS[id]=T;ex.dataset.db=JSON.stringify(T);}else{delete TABS[id];ex.dataset.db=ex._db;}
  try{localStorage.setItem(TBKEY,JSON.stringify(TABS));}catch(_){}
  var o=$('.out',ex);if(o){o.hidden=true;o.textContent='';}paintCode(ex);}
function cellVal(s){s=s.trim();return s===''||/^null$/i.test(s)?null:/^-?\d+(\.\d+)?$/.test(s)?+s:s;}
function nameVal(s,d){s=s.trim().replace(/\W+/g,'_');return /^[A-Za-z_]/.test(s)?s:s?'t'+s:d;}
function freeName(p,used){var k=1,u=used.map(function(x){return x.toLowerCase();});while(u.indexOf((p+k).toLowerCase())>=0)k++;return p+k;}
function tabEdit(t,i){
  var inp=function(k,v,l){return '<input type="text" size="4" autocomplete="off" autocapitalize="off" spellcheck="false" data-tb="'+k+'" value="'+esc(v===null?'':String(v))+'"'+(v===null?' placeholder="null"':'')+' aria-label="'+esc(l)+'">';};
  var x=function(a,l){return '<button type="button" class="tbx" tabindex="-1" data-tbdo="'+a+'" aria-label="'+esc(l)+'" title="'+esc(l)+'">✕</button>';};
  return '<div class="tbed"><div class="tbh">'+inp(i+',n',t.name,'Table name')+x('t,'+i,'Remove the table '+t.name)+'</div><table><thead><tr>'+
    t.cols.map(function(c,k){return '<th>'+inp(i+',h,'+k,c,'Column name')+'</th>';}).join('')+'<td class="bare"></td></tr></thead><tbody>'+
    t.rows.map(function(r,j){return '<tr>'+r.map(function(v,k){return '<td>'+inp(i+','+j+','+k,v,t.cols[k]+', row '+(j+1))+'</td>';}).join('')+'<td class="bare">'+x('r,'+i+','+j,'Remove row '+(j+1))+'</td></tr>';}).join('')+
    '<tr>'+t.cols.map(function(c,k){return '<td class="bare">'+(t.cols.length>1?x('c,'+i+','+k,'Remove the column '+c):'')+'</td>';}).join('')+'<td class="bare"></td></tr></tbody></table>'+
    '<div class="tbf"><button type="button" class="minibtn" data-tbdo="R,'+i+'">+ Row</button><button type="button" class="minibtn" data-tbdo="C,'+i+'">+ Column</button></div></div>';}
function tabShow(t){return '<figure class="tcap in"><figcaption>'+esc(t.name)+'</figcaption><div class="tblwrap"><table class="ref matrix"><thead><tr>'+t.cols.map(function(c){return '<th>'+esc(c)+'</th>';}).join('')+'</tr></thead><tbody>'+
  t.rows.map(function(r){return '<tr>'+r.map(function(v){return '<td>'+(v===null?'null':esc(String(v)))+'</td>';}).join('')+'</tr>';}).join('')+'</tbody></table></div></figure>';}
function paintTabs(ex){
  var row=$('.tblrow',ex),ed=!!ex._ted,T=JSON.parse(ex.dataset.db),b=$('[data-tbedit]',ex);
  row.classList.toggle('edit',ed);b.textContent=ed?'Done':'Tables';b.setAttribute('aria-pressed',ed?'true':'false');
  row.innerHTML=ed?T.map(tabEdit).join('')+'<button type="button" class="minibtn tbnew" data-tbdo="T">+ Table</button>':TABS[ex.dataset.py]?T.map(tabShow).join(''):ex._row;}
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-tbedit]');if(b){var ex=b.closest('.ex');ex._ted=!ex._ted;paintTabs(ex);return;}
  var d=e.target.closest('[data-tbdo]');if(!d)return;
  var x=d.closest('.ex'),T=JSON.parse(x.dataset.db),a=d.dataset.tbdo.split(','),t=T[+a[1]],foc=null;
  if(a[0]==='T'){T.push({name:freeName('T',T.map(function(q){return q.name;})),cols:['id','value'],rows:[[1,null]]});foc=(T.length-1)+',n';}
  else if(a[0]==='t')T.splice(+a[1],1);
  else if(a[0]==='R'){t.rows.push(t.cols.map(function(){return null;}));foc=a[1]+','+(t.rows.length-1)+',0';}
  else if(a[0]==='r')t.rows.splice(+a[2],1);
  else if(a[0]==='C'){t.cols.push(freeName('c',t.cols));t.rows.forEach(function(r){r.push(null);});foc=a[1]+',h,'+(t.cols.length-1);}
  else if(a[0]==='c'){t.cols.splice(+a[2],1);t.rows.forEach(function(r){r.splice(+a[2],1);});}
  saveTabs(x,T);paintTabs(x);var f=foc&&$('[data-tb="'+foc+'"]',x);if(f){f.focus({preventScroll:true});f.select();}});
document.addEventListener('input',function(e){
  var i=e.target;if(!i.matches||!i.matches('[data-tb]'))return;var x=i.closest('.ex'),T=JSON.parse(x.dataset.db),a=i.dataset.tb.split(','),t=T[+a[0]];
  if(a[1]==='n')t.name=nameVal(i.value,t.name);else if(a[1]==='h')t.cols[+a[2]]=nameVal(i.value,t.cols[+a[2]]);else t.rows[+a[1]][+a[2]]=cellVal(i.value);
  saveTabs(x,T);});
document.addEventListener('change',function(e){   /* a name shows what is really used */
  var i=e.target;if(!i.matches||!i.matches('[data-tb]'))return;var a=i.dataset.tb.split(','),t=JSON.parse(i.closest('.ex').dataset.db)[+a[0]];
  if(a[1]==='n')i.value=t.name;else if(a[1]==='h')i.value=t.cols[+a[2]];else i.placeholder=t.rows[+a[1]][+a[2]]===null?'null':'';});

/* ---------- every Python and SQL box can be edited and reset ---------- */
var CKEY=KEY+'_code',CODE={};try{CODE=JSON.parse(localStorage.getItem(CKEY)||'{}')||{};}catch(_){}
function setupCode(root){
  var u=root.closest('.unit'),sid=u?u.dataset.s:'';
  $$('.ex[data-lang="python"],.ex[data-db]',root).forEach(function(ex,k){
    var src=$('script.src',ex),id=sid+'-py'+k;if(!src||ex.dataset.py)return;ex.dataset.py=id;ex._src=src.textContent.replace(/<\\\//g,'</');
    var run=$('[data-run]',ex),mk=function(t,a){var b=document.createElement('button');b.type='button';b.className='minibtn';b.textContent=t;b.dataset[a]='1';run.parentNode.insertBefore(b,run);};
    if(ex.dataset.db){mk('Tables','tbedit');ex._db=ex.dataset.db;ex._row=$('.tblrow',ex).innerHTML;if(TABS[id])ex.dataset.db=JSON.stringify(TABS[id]);}
    mk('Edit','pyedit');mk('Reset','pyreset');if(ex.dataset.db)paintTabs(ex);
    if(CODE[id]!=null)openCode(ex,CODE[id]);else paintCode(ex);});}
/* the colours of the printed script while typing: the same classes (k ow nb nf mi s1 c1) */
var PYK=/^(?:False|None|True|as|assert|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|lambda|nonlocal|pass|raise|return|try|while|with|yield)$/,
  PYB=/^(?:abs|all|any|bool|dict|divmod|enumerate|filter|float|format|input|int|isinstance|len|list|map|max|min|next|open|ord|chr|pow|print|range|reversed|round|set|sorted|str|sum|tuple|type|zip)$/;
function pyHl(v){var def=false;
  return v.replace(/(#[^\n]*)|([rbfuRBFU]{0,2}(?:'''[\s\S]*?(?:'''|$)|"""[\s\S]*?(?:"""|$)|'(?:\\.|[^'\\\n])*'?|"(?:\\.|[^"\\\n])*"?))|(\b\d[\w.]*)|([A-Za-z_]\w*)|([\s\S])/g,function(m,c,s,n,w){
    if(w){var cl=def?'nf':/^(?:and|in|is|not|or)$/.test(w)?'ow':PYK.test(w)?'k':PYB.test(w)?'nb':'';def=w==='def'||w==='class';return cl?'<span class="'+cl+'">'+w+'</span>':w;}
    if(c||s||n){def=false;return '<span class="'+(c?'c1':s?'s1':'mi')+'">'+esc(m)+'</span>';}
    return esc(m);});}
function paintHl(ta){var c=ta.parentNode.querySelector('.edhl code');c.innerHTML=(ta.closest('.ex').dataset.db?sqlHl:pyHl)(ta.value)+'\n';c.style.transform='translate('+(-ta.scrollLeft)+'px,'+(-ta.scrollTop)+'px)';}
document.addEventListener('scroll',function(e){var t=e.target;if(t.matches&&t.matches('.edwrap textarea'))$('.edhl code',t.parentNode).style.transform='translate('+(-t.scrollLeft)+'px,'+(-t.scrollTop)+'px)';},true);
function paintCode(ex){var ed=!!$('textarea',ex);$('[data-pyedit]',ex).hidden=ed;$('[data-pyreset]',ex).hidden=!ed&&!TABS[ex.dataset.py];$('pre:not(.edhl)',ex).hidden=ed;}
function openCode(ex,v){
  var ta=$('textarea',ex);if(!ta){ta=document.createElement('textarea');ta.spellcheck=false;ta.setAttribute('autocapitalize','off');ta.setAttribute('autocomplete','off');ta.setAttribute('aria-label',ex.dataset.db?'SQL query':'Python code');
    var wr=document.createElement('div'),pr=$('pre',ex);wr.className='edwrap';wr.innerHTML='<pre class="hl edhl" aria-hidden="true"><code></code></pre>';wr.appendChild(ta);pr.parentNode.insertBefore(wr,pr);}
  ta.value=v;ta.rows=Math.min(24,v.split('\n').length+1);$('script.src',ex).textContent=v;paintHl(ta);paintCode(ex);return ta;}
function saveCode(ex,v){var id=ex.dataset.py;if(v===null)delete CODE[id];else CODE[id]=v;try{localStorage.setItem(CKEY,JSON.stringify(CODE));}catch(_){}}
document.addEventListener('click',function(e){
  var ed=e.target.closest('[data-pyedit]');if(ed){var ex=ed.closest('.ex');openCode(ex,ex._src).focus();return;}
  var rs=e.target.closest('[data-pyreset]');if(rs){var x=rs.closest('.ex'),ta=$('textarea',x);if(ta)ta.parentNode.remove();$('script.src',x).textContent=x._src;saveCode(x,null);
    if(x.dataset.db){x._ted=false;saveTabs(x,null);paintTabs(x);}
    var o=$('.out',x);if(o){o.hidden=true;o.textContent='';}paintCode(x);toast(x.dataset.db?'The original query and tables are back':'The original code is back');}});
document.addEventListener('input',function(e){var ex=e.target.closest&&e.target.closest('.ex[data-py]');if(ex&&e.target.matches('textarea')){$('script.src',ex).textContent=e.target.value;paintHl(e.target);saveCode(ex,e.target.value);}});
document.addEventListener('keydown',function(e){if(e.key!=='Tab'||!e.target.matches||!e.target.matches('.ex textarea'))return;e.preventDefault();
  var t=e.target,a=t.selectionStart;t.value=t.value.slice(0,a)+'    '+t.value.slice(t.selectionEnd);t.selectionStart=t.selectionEnd=a+4;t.dispatchEvent(new Event('input',{bubbles:true}));});

/* ---------- start ---------- */
applyLay();buildStrip();paintNotes();pullNotes();checkStrip();setInterval(checkStrip,500);
paintTimer();setInterval(function(){if(tRun()){paintTimer();var sv=$('#view-settings');if(sv&&sv.classList.contains('on'))paintSessions();}},1000);
paintSessions(true);pullProg();paintProg();pullAtt();syncTime(true);

if($('#calcbtn'))$('#calcbtn').onclick=function(){var f=$('#gcalc');if(f&&f.classList.contains('show'))closeCalc();else openCalc(null);};
