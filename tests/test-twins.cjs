const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const code=fs.readFileSync('docs/quick.js','utf8');
for(let seed=0;seed<50;seed++){
 const elements={},getElementById=id=>elements[id]??={dataset:{},querySelector:getElementById};
 const items={},store={getItem:k=>items[k],setItem:(k,v)=>items[k]=v};
 const location={pathname:'/quick.html',hash:'',replace:url=>location.pathname=url};
 const play=()=>vm.runInNewContext(code,{document:{getElementById},location,sessionStorage:store,localStorage:store});
 play();
 for(let i=0;i<60&&!items['quick-result'];i++){
  const root=elements['rank-app'].innerHTML;
  if(root.includes('id="next"'))elements.next.onclick();
  else if(seed%2&&!elements.bid.disabled)elements.bid.onclick();
  else elements.pass.onclick();
 }
 assert(items['quick-result']);play();assert.equal(elements['rank-app'].dataset.screen,'quickDone');
 assert.equal(new Set(JSON.parse(items['quick-result']).teams.flat()).size,10);
}
console.log('Quick Draft complete');
