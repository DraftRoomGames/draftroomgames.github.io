'use strict';
(() => {
 const E=window.BlindRankingEngine, pools=window.DraftDailyPools;
 const key='draftroom-daily-v1', count=10;
 const dateKey=(now=new Date())=>now.toISOString().slice(0,10);
 const validDay=day=>typeof day==='string'&&/^\d{4}-\d\d-\d\d$/.test(day)&&Number.isFinite(Date.parse(day))&&dateKey(new Date(day))===day;
 const category=day=>Math.floor(Date.parse(day)/86400000)%2===0?'music':'movies';
 // Same UTC day + immutable v1 pool means the same draw on every device.
 // This is a casual local challenge, not an anti-cheat/verified leaderboard.
 function next(day,seen){
  const choices=pools[category(day)].filter(n=>!seen.includes(n));
  let h=2166136261;
  for(const c of 'DraftRoom daily v1|'+day+'|'+seen.length)h=Math.imul(h^c.charCodeAt(0),16777619)>>>0;
  h^=h>>>16;h=Math.imul(h,0x85ebca6b);h^=h>>>13;h=Math.imul(h,0xc2b2ae35);h^=h>>>16;
  return choices[(h>>>0)%choices.length];
 }
 function reveal(day,g){
  if(g.slots.every(Boolean))return {...g,current:null};
  const current=next(day,g.seen);
  return {...g,current,seen:[...g.seen,current]};
 }
 function start(day){
  if(!validDay(day))throw Error('Invalid challenge date');
  return reveal(day,E.start(category(day),count));
 }
 function place(day,g,rank){
  if(!g.current||!Number.isInteger(rank)||rank<0||rank>=count||g.slots[rank]!==null)throw Error('That rank is unavailable.');
  const slots=g.slots.slice();slots[rank]=g.current;
  return reveal(day,{...g,slots,current:null});
 }
 function restore(day,raw){
  if(!validDay(day)||!raw||raw.category!==category(day)||raw.count!==count)return null;
  const g=E.restore({game:raw}).game;
  if(!g||g.seen.length!==g.slots.filter(Boolean).length+(g.current?1:0))return null;
  const expected=[];
  for(let i=0;i<g.seen.length;i++)expected.push(next(day,expected));
  if(g.seen.some((n,i)=>n!==expected[i])||g.current&&g.current!==expected.at(-1)||g.slots.some(n=>n&&!expected.includes(n)))return null;
  return g;
 }
 window.DraftDaily={key,count,dateKey,validDay,category,start,place,restore};
})();
