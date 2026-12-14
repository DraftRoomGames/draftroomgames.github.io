'use strict';
// Build the public attribution dataset directly from the authoritative image inventory.
const fs=require('node:fs');
const inventory=JSON.parse(fs.readFileSync('docs/artwork-licenses.json','utf8'));
const grouped=new Map();
for(const [key,row] of Object.entries(inventory)){
 if(row.status!=='verified-third-party')continue;
 let entry=grouped.get(row.asset);
 if(!entry){
  entry={asset:row.asset,creator:row.creator,license:row.license,licenseUrl:row.licenseUrl,source:row.source,sourceTitle:row.sourceTitle||row.name,sourceRevision:row.sourceRevision||'',sourceCredit:row.sourceCredit||'',rightsNotes:row.rightsNotes||'',uses:[]};
  grouped.set(row.asset,entry);
 }
 entry.uses.push({name:row.name,category:row.category});
}
const assets=[...grouped.values()].sort((a,b)=>a.uses[0].name.localeCompare(b.uses[0].name));
const statistics=Object.fromEntries(['verified-third-party','original'].map(status=>[status,Object.values(inventory).filter(row=>row.status===status).length]));
fs.writeFileSync('docs/artwork-credits-data.json',JSON.stringify({statistics,assets},null,0)+'\n');
console.log('Credits:',assets.length,'distinct licensed files;',statistics);
