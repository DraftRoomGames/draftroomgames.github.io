/* Local daily scores and spoiler-free result comparisons. No network or identity. */
'use strict';
(function(){
 const key='draftroom-daily-scores-v1', DAY=86400000;
 function validDay(day){return typeof day==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(day)&&Number.isFinite(Date.parse(day))&&new Date(day).toISOString().slice(0,10)===day;}
 function category(day){return Math.floor(Date.parse(day)/DAY)%2===0?'music':'movies';}
 function validScore(score){return typeof score==='number'&&Number.isFinite(score)&&score>=0&&score<=100&&Math.abs(Math.round(score*10)-score*10)<1e-8;}
 function clean(raw,today){
  const scores={};
  for(const [day,score] of Object.entries(raw||{}))if(validDay(day)&&day<=today&&validScore(score))scores[day]=score;
  return scores;
 }
 function stats(scores,today){
  const days=Object.keys(clean(scores,today)).sort(), previous=day=>new Date(Date.parse(day)-DAY).toISOString().slice(0,10);
  let day=days.includes(today)?today:previous(today),streak=0;
  const set=new Set(days);while(set.has(day)){streak++;day=previous(day);}
  return {played:days.length,streak};
 }
 function code(day,score){return validDay(day)&&validScore(score)?'DRD1-'+day+'-'+score.toFixed(1):'';}
 function parse(text,day){
  if(typeof text!=='string'||text.length>1000||!validDay(day))return null;
  const matches=[...text.matchAll(/\bDRD1-(\d{4}-\d{2}-\d{2})-(\d{1,3}\.\d)\b/g)];
  if(matches.length!==1||matches[0][1]!==day)return null;
  const score=Number(matches[0][2]);return validScore(score)?score:null;
 }
 const api={key,clean,stats,code,parse,category};
 if(typeof module!=='undefined'&&module.exports)module.exports=api;
 if(typeof window!=='undefined')window.DraftDailyResults=api;
})();
