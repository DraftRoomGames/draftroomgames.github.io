'use strict';
const assert=require('node:assert/strict');
const {collect,hash}=require('../tools/collect-feedback.cjs');
(async()=>{
 const token='test-id-token',refresh='test-refresh-token';
 const paths=[];
 const item=DraftPools.movies.items[0][0];
 const records={privateUid:{0:{id:'a'.repeat(64),item:hash(JSON.stringify(['movies',item])),model:1,reason:1,s0:95,s1:95,s2:95,s3:95,s4:95}}};
 global.fetch=async(url,opts)=>{
  const u=new URL(url);paths.push(u.hostname+u.pathname);
  if(u.hostname==='securetoken.googleapis.com'){assert.equal(opts.method,'POST');assert.equal(opts.body.get('refresh_token'),refresh);return {ok:true,json:async()=>({id_token:token})};}
  assert.equal(u.pathname,'/ratingFeedbackV2.json');assert.equal(u.searchParams.get('auth'),token);
  return {ok:true,json:async()=>records};
 };
 delete process.env.DRAFTROOM_FEEDBACK_REVIEW_TOKEN;delete process.env.DRAFTROOM_FEEDBACK_REVIEW_REFRESH_TOKEN;
 await assert.rejects(collect,/restricted reviewer credential/);assert.equal(paths.length,0);
 process.env.DRAFTROOM_FEEDBACK_REVIEW_REFRESH_TOKEN=refresh;
 const aggregate=await collect();assert.equal(aggregate[0].name,item);assert.equal(aggregate[0].count,1);
 assert(!JSON.stringify(aggregate).includes('privateUid'));assert(!JSON.stringify(aggregate).includes(token));assert.equal(paths.length,2);
 process.env.DRAFTROOM_FEEDBACK_REVIEW_TOKEN=token;
 await collect();assert.equal(paths.length,3);
 console.log('PASS: restricted reviewer refresh uses only Firebase token exchange and dedicated feedback inbox; no identifiers in aggregate.');
})().catch(e=>{console.error(e);process.exitCode=1;});
