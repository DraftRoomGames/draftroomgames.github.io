'use strict';
(()=>{
const root=document.getElementById('rank-app'),day=Math.floor(Date.now()/86400000);
const key='dr-twins-v1',today=d=>new Date(d*86400000).toISOString().slice(0,10);
const names=['Ace Rivers','Kit Stone','Cleo Park','Jo Vega','Drew Frost','Rae West','Sky Bell','Alex Moss','Robin Day','Jules Fox'];
const styles=['A fearless dunker','A deep-range shooter','An assist machine','A quick finisher','A shot blocker','A calm playmaker','A rebound specialist','A crafty defender','A corner shooter','A fast-break threat'];
const path=location.pathname.split('/').pop();
const raw=location.hash.slice(1).match(/^d(\d{5})(?:-s(\d{1,3}))?$/);
const target=raw&&+raw[1]<=day&&+raw[1]>=20000?raw:null;
let d=target?+target[1]:day,goal=target&&+target[2]<=500?+target[2]:0;
let history={},saved=true;
try{const a=JSON.parse(localStorage.getItem(key)||'{}');for(const [k,v] of Object.entries(a))if(/^\d{5}$/.test(k)&&+k<=day&&Number.isInteger(v)&&v>=0&&v<=500)history[k]=v}catch{saved=false}
function streak(){let n=0,i=day in history?day:day-1;while(i in history){n++;i--}return n}
function deck(){
 let seed=d*4177;
 function random(n){seed=seed*16807%2147483647;return seed%n}
 const cards=names.map((name,i)=>({name,hint:styles[i],rating:60+random(41),cap:2+random(6)}));
 for(let i=9;i>1;i--){const j=1+random(i);[cards[i],cards[j]]=[cards[j],cards[i]]}
 cards[0].cap=d%3===0?15:4+random(6);
 return cards;
}
let cards,teams=[[],[]],credits=[20,20],leading=0,amount=1,notice='',sold=false;
const total=i=>teams[i].reduce((sum,id)=>sum+cards[id].rating,0);
const index=()=>teams[0].length+teams[1].length;
function rosters(show){
 return '<div class="teams">'+teams.map((ids,i)=>'<div class="team"><span class="mini" aria-hidden="true">• •</span><b>'+(i?'Max · CPU':'Leo · You')+'</b><br>'+(show?total(i)+' points':credits[i]+' cr · '+ids.length+'/5')+ids.map(id=>'<small>'+cards[id].name+(show?' · '+cards[id].rating:'')+'</small>').join('')+'</div>').join('')+'</div>';
}
function intro(){
 return '<div class="strip"><span class="tag">The DraftRoom Twins · '+today(d)+'</span><a href="./">Exit game</a></div>'+(goal?'<p>Friend challenge · Beat '+goal+' points</p>':'');
}
function award(i,price){
 const id=index();
 credits[i]-=price;teams[i].push(id);
 notice=(i?'Max wins ':'You win ')+cards[id].name+' for '+price+' cr.';
 leading=0;amount=1;sold=true;draw();
}
function next(){
 sold=false;notice='';
 if(index()===10){finish();return}
 if(teams[0].length===5||teams[1].length===5||!credits[0]||!credits[1]){
  const i=teams[0].length===5?1:teams[1].length===5?0:credits[0]?0:credits[1]?1:index()%2;
  award(i,0);return;
 }
 draw();
}
function bid(){
 if(amount<=leading||amount>credits[0])return;
 if(amount>=Math.min(cards[index()].cap,credits[1])){award(0,amount);return}
 leading=amount+1;amount=Math.min(leading+1,credits[0]);notice='Max counters with '+leading+' cr.';draw();
}
function draw(){
 const c=cards[index()-(sold?1:0)];
 root.innerHTML=intro()+'<div class="tag" style="margin-top:24px">Pick '+(index()+Number(!sold))+' / 10 · Basketball</div><h1>'+c.name+'</h1><p>'+c.hint+'. Ratings stay hidden until the end.</p>'+
 '<p role="status">'+(notice||'Open at 1 credit or pass to Max.')+'</p>'+
 (sold?'<button class="go" id="next">'+(index()===10?'See who won':'Next player')+' →</button>':
 '<div class="actions"><div class="amount"><button aria-label="Decrease bid" id="minus">−</button><output>'+amount+' cr</output><button aria-label="Increase bid" id="plus">+</button></div><button class="go" id="bid">Bid</button><button id="pass">Pass</button></div>')+
 rosters(false)+'<small>Build a team of five. Highest total rating wins. A pass gives Max the player at his bid or 1 credit. When only one team can bid, it fills open spots for free. Fictional credits only.</small>';
 const el=id=>document.getElementById(id);
 if(sold){el('next').onclick=next;return}
 const update=()=>{
   el('minus').disabled=amount<=leading+1;el('plus').disabled=amount>=credits[0];
   el('bid').disabled=amount<=leading;el('bid').textContent=amount<=leading?'Outbid':'Bid '+amount;
   root.querySelector('output').textContent=amount+' cr';
 };
 el('minus').onclick=()=>{amount--;update()};el('plus').onclick=()=>{amount++;update()};
 el('bid').onclick=bid;el('pass').onclick=()=>award(1,leading||1);update();
}
function finish(){
 history[d]=Math.max(total(0),history[d]||0);
 try{localStorage.setItem(key,JSON.stringify(history))}catch{saved=false}
 try{
  sessionStorage.setItem('twins-result',JSON.stringify({d,goal,teams,saved}));
  location.replace('./twins-result.html');
 }catch{result()}
}
function result(){
 const a=total(0),b=total(1);
 const winner=a===b?'Split the slice!':a>b?'Leo takes the slice!':'Max takes the slice!';
 const link='https://draftroomgames.github.io/twins.html#d'+d+'-s'+a;
 const message='I scored '+a+' against Max. Can you beat my five? '+link;
 root.innerHTML=intro()+'<h1>'+winner+'</h1><p>'+a+' to '+b+' · '+(goal?(a>goal?'Challenge won! ':'Target '+goal+'. '):'')+(saved?'Daily streak '+streak()+' · Best for this draft '+(history[d]||a):'Storage unavailable. This score is temporary.')+'</p>'+rosters(true)+
 '<div class="actions"><a class="go" href="./twins-rematch.html'+(d===day&&!goal?'':'#d'+d+(goal?'-s'+goal:''))+'">Rematch</a><button id="challenge">Challenge a friend</button><button id="download">Save scorecard</button></div><p role="status" id="feedback"></p><div class="choices"><a href="./?category=nba#create">Play a friend live</a><a href="./blind-ranking.html#daily">Daily rankings</a><a href="./twins.html">Today’s draft</a></div>';
 const info=document.getElementById('feedback');
 document.getElementById('challenge').onclick=async()=>{
  try{if(navigator.share){await navigator.share({text:message});return}await navigator.clipboard.writeText(message);info.textContent='Challenge link copied.'}
  catch(e){if(e.name!=='AbortError'){info.style.overflowWrap='anywhere';info.textContent=message}}
 };
 document.getElementById('download').onclick=()=>{
  const canvas=document.createElement('canvas');canvas.width=canvas.height=1080;const ctx=canvas.getContext('2d');
  ctx.fillStyle='#172536';ctx.fillRect(0,0,1080,1080);
  function line(t,y,size,color='#fff8e7'){ctx.fillStyle=color;ctx.font='bold '+size+'px system-ui';ctx.fillText(t,74,y,932)}
  line('DR   /   THE DRAFTROOM TWINS',110,42,'#dbfa88');line(today(d)+'   •   Basketball',185,36);
  line(a+'  –  '+b,420,162,'#ffad55');line(winner,520,62);
  teams[0].forEach((id,i)=>line(cards[id].name+'   '+cards[id].rating,610+i*54,36));
  line('Can you beat my five?',950,53,'#dbfa88');line('draftroomgames.github.io/twins.html',1015,34);
  const el=document.createElement('a');el.download='DraftRoom-'+today(d)+'.png';el.href=canvas.toDataURL();el.click();
 };
}
if(path==='twins-result.html'){
 let r;
 try{r=JSON.parse(sessionStorage.getItem('twins-result'))}catch{}
 if(!r||!Number.isInteger(r.d)||r.d<20000||r.d>day||!Array.isArray(r.teams)||r.teams.length!==2||!r.teams.every(a=>Array.isArray(a)&&a.length===5&&a.every(i=>Number.isInteger(i)&&i>=0&&i<10))||new Set(r.teams.flat()).size!==10){root.innerHTML='<a href="./twins.html">Start a new draft →</a>';return}
 d=r.d;teams=r.teams;saved=!!r.saved;goal=Number.isInteger(r.goal)&&r.goal>=0&&r.goal<=500?r.goal:0;
 cards=deck();result();root.dataset.screen='twinsDone';
}else{
 cards=deck();draw();root.dataset.screen=path==='twins-rematch.html'?'twinsReplay':'twinsPlay';
}
})();
