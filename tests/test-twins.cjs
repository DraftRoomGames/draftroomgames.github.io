const fs=require('node:fs'),assert=require('node:assert/strict');
const home=fs.readFileSync('docs/index.html','utf8');
assert(home.includes('id="instant"')&&!home.includes('href="./quick.html"'));
const front=fs.readFileSync('docs/front.js','utf8');
assert(front.includes("DraftNetwork.api('create'")&&front.includes("category:'nba'")&&front.includes("action:'start'"));
for(const page of ['quick','quick-result','quick-rematch'])assert(fs.readFileSync('docs/'+page+'.html','utf8').includes('url=./?category=nba'));
