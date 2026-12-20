'use strict';
const by=id=>document.getElementById(id);
const write=(id,s)=>{by(id).textContent=s};
const sections={
 grade:[by('pageTitle').innerHTML,by('lede').textContent],
 search:['The missing <em>ten.</em>',"My test list has four 2s, three 8s and no 10s. I picked 10 for the final test in my script."],
 fib:['I already know <em>that one.</em>',"I wrote Fibonacci three times. This is the difference a little dictionary made to the recursive version."]
};
function section(id){
 if(!Object.keys(sections).includes(id))id='grade';
 Object.keys(sections).forEach(k=>by(k).hidden=k!==id);
 document.querySelectorAll('[data-part]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.part===id)));
 by('pageTitle').innerHTML=sections[id][0];write('lede',sections[id][1]);
 if(/^https?:$/.test(location.protocol))history.replaceState(null,'','#'+id);
}
document.querySelectorAll('[data-part]').forEach(b=>b.onclick=()=>section(b.dataset.part));
section(window.studioIn?window.studioIn.hash.slice(1):location.hash.slice(1));
window.addEventListener('hashchange',()=>section(location.hash.slice(1)));
const cut=by('cut');
function grade(x){
 cut.value=x;
 const k=Number(cut.value),m=(85+90)/2,pass=m>=k;
 write('cutRead',k);write('inlineCut',k);write('gradeOut',pass?'pass':'fail');
 by('gradeOut').classList.toggle('pass',pass);
 write('gradeWhy',m===k?'Exactly 87.5 passes. The equals sign makes the difference.':pass?
 'The mean clears the cutoff by '+(m-k)+'. The marks are unchanged. It still never says A.':
 'The mean misses the cutoff by '+(k-m)+'. The comment has no say in the result.');
}
cut.oninput=()=>grade(cut.value);by('tie').onclick=()=>grade(87.5);by('orig').onclick=()=>grade(90);grade(90);
const array=[1,2,2,2,2,3,3,5,6,7,8,8,8],cursor=by('cursor');
let frames=[],key;
function trace(k){
 key=k;frames=[];
 let first=null,last=null;
 for(const side of ['first','last']){
  let lo=0,hi=array.length-1;
  while(lo<=hi){
   const mid=Math.floor((lo+hi)/2),v=array[mid],hit=v===key;
   const left=v>key||(hit&&side==='first');
   if(hit){if(side==='first')first=mid;else last=mid;}
   const reason=(hit?'A match at index '+mid+'. Keep it and look ':v+(left?' > ':' < ')+key+'. Look ')+(left?'left.':'right.');
   frames.push({lo,hi,mid,first,last,side,reason});
   if(left)hi=mid-1;else lo=mid+1;
  }
  if(side==='first'&&first===null)first=-1;
  if(side==='last'&&last===null)last=-1;
 }
 frames.push({first,last,done:true});
 document.querySelectorAll('[data-key]').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.key===key)));
 cursor.max=frames.length-1;step(0);
}
function step(v){
 cursor.value=v;const i=Number(cursor.value),f=frames[i];
 write('stepNo',(i+1)+' / '+frames.length);
 by('array').innerHTML=array.map((n,j)=>{
  const c=f.done?(n===key?'seen':'muted'):j===f.mid?'mid':j<f.lo||j>f.hi?'muted':n===key&&(f.first===j||f.last===j)?'seen':'';
  return '<div class="cell '+c+'">'+n+'</div>';
 }).join('');
 by('positions').innerHTML=array.map((n,j)=>'<div class="cell">'+j+'</div>').join('');
 write('first',f.first===null?'?':f.first);write('last',f.last===null?'?':f.last);
 write('operation',f.done?'Count the matches':f.side+' position / index '+f.mid);
 write('reason',f.done?(f.first<0?'Neither search found '+key+'.':'Both searches are finished.'):f.reason);
 const miss=f.first===-1,count=miss?0:f.last-f.first+1;
 write('calc',f.done?(miss?'if first == -1: return 0':f.last+' - '+f.first+' + 1 = '+count):'last - first + 1');
 write('answer',f.done?(miss?'The unguarded formula gives −1 − (−1) + 1 = 1. My missing-value check returns zero.':key+' appears '+count+' times. Both endpoints count.'):'The outline shows the midpoint. Dimmed values are outside this search interval.');
 by('prev').disabled=i===0;by('next').disabled=by('end').disabled=!!f.done;
}
cursor.oninput=()=>step(cursor.value);by('prev').onclick=()=>step(+cursor.value-1);by('next').onclick=()=>step(+cursor.value+1);by('end').onclick=()=>step(cursor.max);
document.querySelectorAll('[data-key]').forEach(b=>b.onclick=()=>trace(+b.dataset.key));trace(10);
function countFib(n,useMemo){
 const memo=new Map(),bins=Array(n+1).fill(0);
 function fib(k){
  bins[k]++;
  if(useMemo&&memo.has(k))return memo.get(k);
  if(k<=1)return k;
  const a=fib(k-1)+fib(k-2);if(useMemo)memo.set(k,a);return a;
 }
 const answer=fib(n);return {answer,bins,calls:bins.reduce((x,y)=>x+y,0)};
}
function compare(value){
 by('n').value=value;
 const n=Number(by('n').value),a=countFib(n,false),b=countFib(n,true);
 write('nRead',n);write('plain',a.calls);write('memo',b.calls);
 by('bar1').style.width='100%';by('bar2').style.width=(100*b.calls/a.calls)+'%';
 let g='<title>Calls by argument, from 0 to '+n+'</title><path d="M0 160H440" stroke="#7891a6"/>';
 const step=434/(n+1),w=Math.min(step*.32,21),scale=126/Math.max(...a.bins);
 a.bins.forEach((freq,i)=>{
  const x=3+(i+.5)*step,h=freq*scale,h2=b.bins[i]*scale;
  g+='<g text-anchor="middle" font-size="14" font-family="monospace" fill="#dae2ea"><title>fib('+i+'), '+freq+' plain, '+b.bins[i]+' with memo</title><rect x="'+(x-w)+'" y="'+(160-h)+'" height="'+h+'" width="'+w+'" fill="#ffb783"/><rect x="'+x+'" y="'+(160-h2)+'" height="'+h2+'" width="'+w+'" fill="#9bd7c6"/><text x="'+x+'" y="182">'+i+'</text><text x="'+x+'" y="'+(150-h)+'" font-size="'+(n>10?10:13)+'">'+freq+'</text></g>';
 });
 by('fibmap').innerHTML=g;write('saved','fib('+n+') = '+a.answer+'. Caching saved '+(a.calls-b.calls)+' calls. Each trial starts with an empty cache.');
}
by('n').oninput=()=>compare(by('n').value);by('five').onclick=()=>compare(5);by('sixteen').onclick=()=>compare(16);compare(5);
