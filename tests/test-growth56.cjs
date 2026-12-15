'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs');
const D=require('../docs/daily-results'), R=require('../docs/ranking-routes'), L=require('../docs/launch');
const today='2026-12-15';
assert.deepEqual(D.clean({'2026-12-14':90,'2026-12-15':88.2,'2026-12-16':80,'2026-02-30':99,'__proto__':999,'2026-12-13':-1},today),{'2026-12-14':90,'2026-12-15':88.2});
assert.deepEqual(D.stats({'2026-12-13':33,'2026-12-14':80},today),{played:2,streak:2});
assert.deepEqual(D.stats({'2026-12-13':80},today),{played:1,streak:0});
assert.equal(D.parse('I scored 88.2!\n'+D.code(today,88.2),today),88.2);
assert.equal(D.parse('DRD1-2026-12-14-88.2',today),null);
assert.equal(D.parse('DRD1-2026-12-15-100.1',today),null);
assert.equal(D.parse('DRD1-2026-12-15-80.0 DRD1-2026-12-15-80.0',today),null);
const share=L.shareData({shareKind:'ranking',shareCategory:'movies',shareDay:today,shareCount:'10',shareScore:'88.2',name:'SECRET',room:'SECRET'});
assert.equal(D.parse(share.text,today),88.2);assert(!JSON.stringify(share).includes('SECRET'));
for(const [screen,path] of Object.entries(R.routes)){
 assert.equal(R.path(screen),path);
 const html=fs.readFileSync('docs'+path,'utf8');
 if(screen!=='setup'){assert(html.includes('noindex, follow'));assert(!fs.readFileSync('docs/sitemap.xml','utf8').includes(path));}
}
assert(R.canNavigate(new URL('https://draftroomgames.github.io/blind-ranking.html'),'start'));
assert(!R.canNavigate(new URL('https://draftroomgames.github.io/blind-ranking.html?room=PRIVATE'),'start'));
assert(!R.canNavigate(new URL('https://draftroomgames.github.io/blind-ranking.html#PRIVATE'),'start'));
assert(!R.canNavigate(new URL('https://draftroomgames.github.io/'),'start'));
assert(!R.canNavigate(new URL('https://draftroomgames.github.io/ranking-play.html'),'start'));
for(const name of ['blind-rank-songs','blind-rank-movies','song-auction','movie-auction','basketball-draft','daily-challenge']){
 const p=name+'.html', html=fs.readFileSync('docs/'+p,'utf8');
 assert(html.includes('rel="canonical" href="https://draftroomgames.github.io/'+p+'"'));
 assert(html.includes('class="topic-play"')&&html.includes('name="description"'));
 assert(fs.readFileSync('docs/sitemap.xml','utf8').includes('/'+p));
}
console.log('PASS: local daily streaks, same-date comparisons, no private fields, safe public routes and topic SEO.');
