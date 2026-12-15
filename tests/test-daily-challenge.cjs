'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
global.window=global;
for(const n of ['pools','new-pools','scenic-pools','bonus-pools','expansion-pools','film-judging','music-judging','rating-balance','vacation-pool','blind-ranking-pools','blind-ranking-assessments','blind-ranking-engine','artwork-index','daily-pools','daily-challenge'])require('../docs/'+n);
const D=DraftDaily,E=BlindRankingEngine, {cardData,drawCard,shareData}=require('../docs/launch');
assert.equal(D.dateKey(new Date('2026-12-14T00:00:00Z')),'2026-12-14');
assert(D.validDay('2026-12-14')&&!D.validDay('2026-02-30'));
assert.notEqual(D.category('2026-12-14'),D.category('2026-12-15'));
for(const day of ['2026-12-14','2026-12-15','2027-01-01','2027-01-02']){
 let a=D.start(day),b=D.start(day);assert.deepEqual(a,b);
 for(let i=0;i<10;i++){
  assert.equal(a.current,b.current);
  assert.deepEqual(D.restore(day,a),a);
  assert(!('future' in a)&&!('deck' in a));
  a=D.place(day,a,i);b=D.place(day,b,9-i);
  assert.deepEqual(a.seen,b.seen);
 }
 assert(a.current===null&&new Set(a.slots).size===10);
 assert.deepEqual(D.restore(day,a),a);
 assert.throws(()=>D.place(day,a,0));
 assert(E.score(a).score>=0&&E.score(a).score<=100);
 assert.equal(D.restore(day,{...a,seen:a.seen.slice().reverse()}),null);
}
assert.notDeepEqual(D.start('2026-12-14').seen,D.start('2026-12-16').seen);
const d={shareKind:'ranking',shareCategory:'music',shareCount:'10',shareScore:'85.6',shareDay:'2026-12-14',room:'ROOMPRIVATE',name:'NAMEPRIVATE'};
assert.match(shareData(d).text,/2026-12-14 UTC/);assert(shareData(d).url.endsWith('daily-challenge.html'));
assert.equal(cardData(d).value,'85.6');assert.equal(cardData(d).date,'2026-12-14 UTC');
assert(!JSON.stringify(cardData({...d,shareKind:'auction',shareCategory:'PRIVATE LABEL',shareRank:'1',shareTotal:'4'})).includes('PRIVATE'));
const painted=[];const canvas={getContext:()=>({fillRect(){},strokeRect(){},fillText(s){painted.push(s);},measureText(s){return{width:s.length*55};}})};
assert(drawCard(canvas,d));assert.deepEqual([canvas.width,canvas.height],[1080,1080]);assert(painted.includes('85.6')&&painted.includes('2026-12-14 UTC'));
assert(!painted.some(x=>x.includes('PRIVATE')));
const html=fs.readFileSync('docs/blind-ranking.html','utf8');
const scripts=[...html.matchAll(/<script defer src="\.\/([^"?]+)\?v=\d+"/g)].map(m=>m[1]);
assert(scripts.includes('solo-catalog.js')&&!scripts.includes('pools.js')&&!scripts.includes('artwork-index.js'));
const ctx={window:null};ctx.window=ctx;vm.createContext(ctx);
for(const f of ['solo-catalog.js','blind-ranking-pools.js','blind-ranking-assessments.js','blind-ranking-engine.js','daily-pools.js','daily-challenge.js'])vm.runInContext(fs.readFileSync('docs/'+f,'utf8'),ctx);
for(const cat of ['music','movies']){
 assert.equal(JSON.stringify(ctx.BlindRankingEngine.catalog(cat)),JSON.stringify(E.catalog(cat)));
 for(const n of BlindRankingPools[cat])assert.equal(ctx.DraftArtwork[cat+'|'+n],DraftArtwork[cat+'|'+n]);
}
console.log('PASS: same daily draw across independent players, immutable placements and restore, separate regular engine, accurate compact catalog, private share-card output.');
