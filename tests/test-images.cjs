'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto');
global.window=global;
for(const f of ['pools','new-pools','scenic-pools','bonus-pools','expansion-pools','vacation-pool','blind-ranking-pools','artwork-index','images'])require('../docs/'+f);
const inventory=JSON.parse(fs.readFileSync('docs/artwork-licenses.json')),expect=new Set();
for(const [id,p] of Object.entries(DraftPools))for(const [name] of p.items)expect.add(id+'|'+name);
for(const [id,items] of Object.entries(BlindRankingPools))for(const name of items)expect.add(id+'|'+name);
assert.equal(Object.keys(inventory).length,expect.size);
assert.equal(Object.keys(DraftArtwork).length,expect.size);
for(const key of expect){
 const [cat,...name]=key.split('|'),row=inventory[key];assert(row&&row.creator&&row.license&&row.evidence&&row.source,key);
 assert(['original','verified-third-party'].includes(row.status),key);
 assert.equal(DraftImages.url(cat,name.join('|')),'./artwork/'+row.asset,key);
 const bytes=fs.readFileSync('docs/artwork/'+row.asset);
 if(row.asset.endsWith('.svg')){
  assert(row.status==='original'&&['tools/build-entertainment-art.py','tools/build-extra-art.py'].includes(row.source),key);
  assert(/^[a-f0-9]{20}\.svg$/.test(row.asset),key);
  const svg=bytes.toString('utf8');
  assert(svg.startsWith('<svg xmlns="http://www.w3.org/2000/svg" width="720" height="480"'),key);
  // Static local vectors only: no script, event, embedded image, external resource, link or HTML.
  assert(!/<(?:script|foreignObject|image|use|style|a)\b|<!|\bon[a-z]+\s*=|\b(?:href|src)\s*=|javascript:|data:|https?:\/\/(?!www\.w3\.org\/2000\/svg")/i.test(svg),key);
  for(const match of svg.matchAll(/url\(([^)]*)\)/g))assert(/^#[a-z]+$/.test(match[1]),key);
  for(const match of svg.matchAll(/<\/?([a-zA-Z]+)\b/g))assert(['svg','defs','linearGradient','radialGradient','stop','clipPath','g','path','circle','ellipse','rect','polygon','polyline','text'].includes(match[1]),key);
  assert(row.creationPromptSummary&&row.rightsNotes,key);
 }else assert.equal(bytes.subarray(0,4).toString(),'RIFF',key);
 assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),row.sha256,key);
 if(row.status==='verified-third-party'){
  assert(/^https:\/\/creativecommons\.org\/(?:licenses\/(?:by|by-sa)\/[234]\.0|publicdomain\/(?:zero|mark)\/1\.0)\/$/.test(row.licenseUrl),key);
  assert(/^https:\/\/commons\.wikimedia\.org\/wiki\/File:/.test(row.source),key);
  if(row.sourceRevision){
   assert(/^https:\/\/commons\.wikimedia\.org\/w\/index\.php\?oldid=\d+$/.test(row.sourceRevision),key);
   assert(/^[a-f0-9]{40}$/.test(row.sourceFileSha1),key);
   assert(row.verificationMethod&&row.sourceTitle&&row.verificationDate&&row.rightsNotes,key);
  }
 }
}
assert.deepEqual(new Set(fs.readdirSync('docs/artwork')),new Set(Object.values(inventory).map(x=>x.asset)));
assert(!fs.existsSync('docs/image-cache')&&!fs.existsSync('docs/expanded-images'));
assert(!DraftImages.url('custom','test'));
for(const p of ['index.html','blind-ranking.html']){
 const s=fs.readFileSync('docs/'+p,'utf8');assert(s.includes(p==='index.html'?'artwork-index.js':'solo-catalog.js'));assert(!/image-cache|image-references|setup-photos|expansion-images/.test(s));
}
for(const f of ['images.js','blind-ranking.js'])assert(!/https?:\/\/|DraftLocalImages|DraftImageReferences|DraftExpandedImageReferences/.test(fs.readFileSync('docs/'+f,'utf8')),f);
const brand={'draftroom-icon.png':'7ab4adbd7271cc5a7117f70c24262cb8f4e11e6b755dd0515a4ec61f669de299','draftroom-social.png':'5a7c3c9f70bde71d2c81b6d2932e8830ceccdd435e143594f719fb4ab55c0010'};
function media(dir){for(const ent of fs.readdirSync(dir,{withFileTypes:true})){const file=path.join(dir,ent.name);if(ent.isDirectory()){media(file);continue;}if(!/\.(png|jpe?g|gif|svg|avif|webp|ico|bmp|tiff?)$/i.test(file))continue;
 if(dir==='docs/artwork')continue;
 assert(dir==='docs'&&brand[ent.name],'Uninventoried public image: '+file);
 assert.equal(crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex'),brand[ent.name]);
}}
media('docs');
const upgraded=Object.values(inventory).filter(x=>['marvel','anime','pokemon','games'].includes(x.category));
assert.equal(upgraded.length,434);
assert(upgraded.every(x=>x.asset.endsWith('.svg')&&x.status==='original'));
assert.equal(new Set(upgraded.map(x=>x.asset)).size,upgraded.length);
const credits=JSON.parse(fs.readFileSync('docs/artwork-credits-data.json'));
const credited=Object.values(inventory).filter(x=>x.status==='verified-third-party');
assert.equal(credits.statistics['verified-third-party'],credited.length);
assert.equal(credits.statistics.original,expect.size-credited.length);
const creditByAsset=new Map(credits.assets.map(x=>[x.asset,x]));
for(const row of credited){const a=creditByAsset.get(row.asset);assert(a&&a.creator===row.creator&&a.license===row.license&&a.source===row.source);assert(a.uses.some(x=>x.category===row.category&&x.name===row.name));}
assert.equal(creditByAsset.size,new Set(credited.map(x=>x.asset)).size);

console.log('PASS: '+expect.size+' complete image associations, verified inventory and byte hashes, local-only delivery, no obsolete image sources.');
