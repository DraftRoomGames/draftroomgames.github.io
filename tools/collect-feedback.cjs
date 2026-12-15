'use strict';
// Fetches only the dedicated anonymized inbox, never room records.
const fs=require('node:fs'), crypto=require('node:crypto');
global.window=global;
for(const f of ['pools','new-pools','scenic-pools','bonus-pools','expansion-pools','film-judging','music-judging','rating-balance','vacation-pool'])require('../docs/'+f);
const config=JSON.parse(fs.readFileSync(require('node:path').join(__dirname,'../docs/network.js'),'utf8').match(/const config=(\{[^\n]+\});/)[1]);
const hash=s=>crypto.createHash('sha256').update(s).digest('hex');
const catalog=new Map(Object.entries(DraftPools).flatMap(([category,p])=>p.items.map(x=>[hash(JSON.stringify([category,x[0]])),{category,name:x[0]}])));
const reasons=['Rating too high','Rating too low','Wrong criterion or matchup'];
function aggregate(raw){
 const groups=new Map(),pairs=new Map();
 const add=row=>{const key=JSON.stringify(row);if(!groups.has(key))groups.set(key,{...row,count:0});groups.get(key).count++;};
 for(const [id,r] of Object.entries(raw||{})){
  if(!/^[a-f0-9]{64}$/.test(id)||!r||Object.keys(r).length!==8||!catalog.has(r.item)||![0,1].includes(r.model)||![1,2,3].includes(r.reason))continue;
  const scores=Array.from({length:5},(_,i)=>r['s'+i]);if(scores.some(x=>!Number.isInteger(x)||x<0||x>100))continue;
  const row={...catalog.get(r.item),model:r.model?'alpha':'original',scores,reason:reasons[r.reason-1]};
  if(/c04fa912d001000[12]$/.test(id)){const p=pairs.get(id.slice(0,48))||{};p[id.at(-1)]=row;pairs.set(id.slice(0,48),p);}
  else add(row);
 }
 for(const {1:a,2:b} of pairs.values())if(a&&b&&a.category===b.category&&a.model===b.model&&a.name!==b.name&&a.reason==='Rating too low'&&b.reason==='Rating too high')add({...a,comparedWith:{name:b.name,scores:b.scores,preference:'rated higher than'}});
 return [...groups.values()].sort((a,b)=>JSON.stringify(a).localeCompare(JSON.stringify(b)));
}
async function json(url,opts={}){const resp=await fetch(url,{...opts,signal:AbortSignal.timeout(20000)});if(!resp.ok)throw Error('Feedback service returned HTTP '+resp.status);return resp.json();}
function flattenV2(records){
 const flat={};
 for(const slots of Object.values(records||{}))for(const row of Object.values(slots||{})){
  if(!row||typeof row.id!=='string')continue;const {id,...report}=row;
  if(!Object.hasOwn(flat,id))flat[id]=report;
 }
 return flat;
}
async function reviewerToken(){
 const direct=process.env.DRAFTROOM_FEEDBACK_REVIEW_TOKEN;
 if(direct)return direct;
 const refresh=process.env.DRAFTROOM_FEEDBACK_REVIEW_REFRESH_TOKEN;
 if(!refresh)throw Error('Private public-site feedback inbox requires a restricted reviewer credential (feedbackReviewer claim). Use an authorized aggregate export until configured.');
 const payload=await json('https://securetoken.googleapis.com/v1/token?key='+encodeURIComponent(config.apiKey),{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams({grant_type:'refresh_token',refresh_token:refresh})});
 if(typeof payload.id_token!=='string')throw Error('Reviewer token refresh failed.');
 return payload.id_token;
}
async function collect(){
 // A short-lived reviewer token with the feedbackReviewer custom claim is required.
 // Never fall back to broad anonymous reads or log credentials. Use only the dedicated inbox.
 const token=await reviewerToken();
 const records=await json(config.databaseURL+'/ratingFeedbackV2.json?auth='+encodeURIComponent(token));
 return aggregate(flattenV2(records));
}
if(require.main===module)(async()=>{const result=process.argv[2]?(() => {const data=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));return aggregate(Object.values(data||{}).some(r=>r?.item)?data:flattenV2(data));})():await collect();console.log(JSON.stringify(result,null,2));})().catch(e=>{console.error(e.message);process.exitCode=1;});
module.exports={aggregate,collect,hash,flattenV2,reviewerToken};
