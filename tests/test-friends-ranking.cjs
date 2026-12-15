'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs');
global.window=global;
for(const f of ['solo-catalog','blind-ranking-pools','blind-ranking-assessments','blind-ranking-engine','daily-pools','friends-ranking-engine'])require('../docs/'+f);
const F=DraftFriends,E=BlindRankingEngine;
for(const cat of ['music','movies'])for(const n of [3,10,20]){
 const code=F.make(cat,n);assert.equal(F.parse(code).count,n);
 let a=F.start(code),b=F.start(code);assert.deepEqual(a,b);
 for(let i=0;i<n;i++){assert.equal(a.current,b.current);assert.deepEqual(F.restore(code,a),a);assert.equal(a.seen.length,i+1);assert(!('deck' in a)&&!('future' in a));assert.throws(()=>F.result(code,a,F.randomId()));a=F.place(code,a,i);b=F.place(code,b,n-i-1);assert.deepEqual(a.seen,b.seen);if(i<n-1)assert.throws(()=>F.place(code,a,i));}
 assert.equal(a.current,null);assert.equal(new Set(a.slots).size,n);
 const id=F.randomId(),packet=F.result(code,a,id),r=F.readResult(code,packet);
 assert.equal(r.score,E.score(a).score);assert.equal(r.id,id);
 assert.equal(F.readResult(F.make(cat,n),packet),null);
 assert.equal(F.readResult(code,packet.slice(0,-n)+'0'.repeat(n)),null);
 assert.equal(F.readResult(code,packet+'.garbage'),null);
 assert.equal(F.restore(code,{...a,seen:a.seen.slice().reverse()}),null);
}
assert.equal(F.parse('fr1-music-21-'+'f'.repeat(32)),null);
for(const page of ['friends-ranking','practice']){
 const html=fs.readFileSync('docs/'+page+'.html','utf8');
 assert(!/network\.js|firebase|analytics\.js|app\.js/.test(html));
 assert(html.includes('referrer" content="no-referrer"'));
}
assert(fs.readFileSync('docs/app.js','utf8').includes('New here? Try a 3-lot practice auction.'));
assert(fs.readFileSync('docs/blind-ranking.js','utf8').includes('Play with friends →'));
console.log('PASS: identical private friend draws, locked independent choices, resume validation, result recomputation, wrong challenge and malformed result rejection, optional local-only links.');
