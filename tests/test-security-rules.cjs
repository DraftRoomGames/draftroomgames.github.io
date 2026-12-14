'use strict';
// Run only under the isolated demo local emulator. No production endpoints, no credentials.
const assert=require('node:assert/strict');
const {createMockUserToken}=require('@firebase/util');
const host=process.env.FIREBASE_DATABASE_EMULATOR_HOST;
assert(host&&/^(127\.0\.0\.1|localhost):\d+$/.test(host),'Local emulator required');
const project='demo-draftroom-security',ns=project+'-default-rtdb';
const tok=(sub,extra={})=>createMockUserToken({sub,...extra},project);
const H=tok('host'),G=tok('guest'),X=tok('stranger'),N=null,REV=tok('review',{feedbackReviewer:true});
async function request(token,path,method='GET',data){
 const url='http://'+host+'/'+path+'.json?ns='+ns+(token&&token!=='owner'?'&auth='+encodeURIComponent(token):'');
 const result=await fetch(url,{method,headers:{'Content-Type':'application/json',...(token==='owner'?{Authorization:'Bearer owner'}:{})},...(data===undefined?{}:{body:JSON.stringify(data)}),signal:AbortSignal.timeout(8000)});
 const response=await result.text();
 return {ok:result.ok,status:result.status,response};
}
async function allowed(t,p,m,d){const result=await request(t,p,m,d);assert(result.ok,p+' '+m+' expected allow: '+result.status+' '+result.response);}
async function denied(t,p,m,d){const result=await request(t,p,m,d);assert(!result.ok&&[401,403].includes(result.status),p+' '+m+' expected deny: '+result.status+' '+result.response);}
(async()=>{
 const room='draftRoomsV5/ABCDEF',hostSeat='a'.repeat(16),guestSeat='b'.repeat(16),initial={hostUid:'host',hostSeat,chatEnabled:false,expires:Date.now()+3600000,accepting:true,state:'{"players":[]}'};
 await allowed('owner','','DELETE');
 await denied(N,'draftRoomsV5');await denied(G,'draftRoomsV5');await denied(X,room,'PUT',initial);await allowed(H,room,'PUT',initial);
 await denied(G,room+'/state');await denied(X,room);
 await denied(X,room+'/joins/guest','PUT',{name:'fake'});await allowed(G,room+'/joins/guest','PUT',{name:'Guest'});
 await allowed(H,room,'PATCH',{'members/guest':{status:'accepted',seat:guestSeat},'joins/guest':null});
 await allowed(G,room+'/state');await denied(G,room);await denied(G,room+'/state','PUT','cheat');
 await denied(G,room+'/requests/guest','PUT',{id:'z'.repeat(32),action:'bid',round:1,amount:1});
 await allowed(G,room+'/requests/guest','PUT',{id:'a'.repeat(32),action:'bid',round:1,amount:1});
 await denied(G,room+'/requests/guest','PUT',{id:'b'.repeat(32),action:'bid',round:1,amount:2});
 const msg=(last,slot,seat=guestSeat,text='hello',id='c'.repeat(12))=>({last,slot,messages:{[slot]:{seat,text,id,time:last}}});
 await denied(G,room+'/chat');await denied(G,room+'/chat/guest','PUT',msg(Date.now(),0));
 await allowed(H,room,'PATCH',{chatEnabled:true});await allowed(G,room+'/chat');await denied(X,room+'/chat');
 await denied(G,room+'/chat/guest','PUT',msg(Date.now(),0,hostSeat));
 const message=msg(Date.now(),0);await allowed(G,room+'/chat/guest','PUT',message);
 await denied(G,room+'/chat/guest','PUT',msg(Date.now()+30000,1));
 await denied(G,room+'/chat/guest','PUT',msg(Date.now(),1));
 await denied(G,room+'/chat/host','PUT',msg(Date.now(),0));
 await new Promise(r=>setTimeout(r,1600));
 const last=Date.now(),second=msg(last,1);second.messages[0]=message.messages[0];await allowed(G,room+'/chat/guest','PUT',second);
 await allowed(H,room,'PATCH',{chatEnabled:false,chat:null});await denied(G,room+'/chat');
 await allowed(H,room,'PATCH',{'members/guest':{status:'banned',reason:'Removed'},'requests/guest':null});await denied(G,room+'/state');await denied(G,room+'/joins/guest','PUT',{name:'again'});
 await allowed(H,room);await allowed(H,room,'DELETE');
 const feedback={id:'a'.repeat(64),item:'b'.repeat(64),model:1,reason:1,s0:90,s1:90,s2:90,s3:90,s4:90};
 await denied(G,'ratingFeedbackV2');await denied(G,'ratingFeedbackV2/stranger/0','PUT',feedback);await denied(G,'ratingFeedbackV2/guest/120','PUT',feedback);
 await allowed(G,'ratingFeedbackV2/guest/0','PUT',feedback);await denied(G,'ratingFeedbackV2/guest/0','PUT',feedback);await denied(X,'ratingFeedbackV2/guest');
 await allowed(REV,'ratingFeedbackV2');await allowed(G,'ratingFeedbackV2/guest');
 await denied(G,'ratingFeedbackV2/guest/1','PUT',{...feedback,text:'personal'});
 await denied(G,'draftRoomsV3/ABCDEF','PUT',initial);
 await allowed('owner',room,'PUT',{...initial,expires:Date.now()-1000});
 await denied(H,room);await denied(H,room,'PATCH',{expires:Date.now()+30000});await allowed(H,room,'DELETE');
 console.log('PASS: Firebase emulator ownership, membership, chat access/seat/flood rules, feedback privacy/caps, expired-room protection, legacy deny and atomic close.');
})().catch(e=>{console.error(e);process.exitCode=1});
