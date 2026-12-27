'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const {eligible}=require('../docs/analytics');
const base='https://draftroomgames.github.io';
for(const p of ['/','/index.html','/blind-ranking.html','/about.html','/privacy.html'])assert(eligible(new URL(base+p)));
for(const u of [base+'/?room=SECRET',base+'/#private',base+'/?utm_source=discord',base+'/unknown.html','http://draftroomgames.github.io/','https://example.com/'])assert(!eligible(new URL(u)));
const code=fs.readFileSync('docs/analytics.js','utf8');
function run(url,session=null,failedStorage=false,screen=null){
 const inserted=[];
 vm.runInNewContext(code,{location:new URL(url),sessionStorage:{getItem(){if(failedStorage)throw Error('storage');return session}},document:{getElementById(){return {dataset:{screen}}},createElement(){return {setAttribute(k,v){this[k]=v}}},head:{appendChild(el){inserted.push(el)}}}});
 return inserted;
}
assert.equal(run(base+'/?room=SECRET').length,0);
assert.equal(run(base+'/', 'existing room').length,0);
assert.equal(run(base+'/',null,true).length,0);
assert.equal(run(base+'/ranking-play.html',null,false,'setup').length,0);
assert.equal(run(base+'/ranking-play.html',null,false,'play').length,1);
assert.equal(run(base+'/ranking-result.html',null,false,'complete').length,1);
assert.equal(run(base+'/daily-result.html',null,false,'dailyComplete').length,1);
assert.equal(run(base+'/ranking-replay.html',null,false,'play').length,1);
assert.equal(run(base+'/ranking-result.html','private',false,'complete').length,0);
const [script]=run(base+'/');assert.equal(script.src,'https://static.cloudflareinsights.com/beacon.min.js');
assert.equal(JSON.parse(script['data-cf-beacon']).spa,false);assert.equal(script.referrerPolicy,'no-referrer');
for(const p of ['index.html','blind-ranking.html','about.html','privacy.html']){
 const html=fs.readFileSync('docs/'+p,'utf8');assert(html.includes('analytics.js?v=56'));
 if(p==='index.html')assert(html.includes('name="google-site-verification"'));
 if(p==='privacy.html')assert(html.includes('Cloudflare Web Analytics'));
}
console.log('PASS: verification, analytics on public pages only, invite/session exclusions, SPA off, privacy notice.');
for (const [page,screen] of [['twins','twinsPlay'],['twins-rematch','twinsReplay'],['twins-result','twinsDone']]){
 const url=base+'/'+page+'.html';
 assert.equal(run(url,null,false,screen).length,1);
 for(const tag of ['?room=private','#d20500-s422'])assert.equal(run(url+tag,null,false,screen).length,0);
 assert.equal(run(url,'saved',false,screen).length,0);
 assert.equal(run(url,null,false,'invalid').length,0);
}
