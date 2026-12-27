const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const code=fs.readFileSync('docs/twins.js','utf8');
for(let seed=0;seed<50;seed++){
 const elements={},getElementById=id=>elements[id]??={dataset:{},querySelector:getElementById};
 const items={},store={getItem:k=>items[k],setItem:(k,v)=>items[k]=v};
 const location={pathname:'/twins.html',hash:'',replace:url=>location.pathname=url};
 const play=()=>vm.runInNewContext(code,{document:{getElementById},location,sessionStorage:store,localStorage:store});
 play();
 for(let i=0;i<60&&!items['twins-result'];i++){
  const root=elements['rank-app'].innerHTML;
  if(root.includes('id="next"'))elements.next.onclick();
  else if(seed%2&&!elements.bid.disabled)elements.bid.onclick();
  else elements.pass.onclick();
 }
 assert(items['twins-result']);play();assert.equal(elements['rank-app'].dataset.screen,'twinsDone');
 assert.equal(new Set(JSON.parse(items['twins-result']).teams.flat()).size,10);
}
console.log('Twins complete');
