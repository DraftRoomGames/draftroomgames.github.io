'use strict';
// Every built-in item gets its own deterministic editorial illustration, without sourcing artwork.
const fs=require('node:fs');
global.window=global;
for(const f of ['pools','new-pools','scenic-pools','bonus-pools','expansion-pools','vacation-pool','blind-ranking-pools'])require('../docs/'+f);
const rows={};
for(const [id,p] of Object.entries(DraftPools))for(const [name,description] of p.items)rows[id+'|'+name]={category:id,name,description};
for(const [id,items] of Object.entries(BlindRankingPools))for(const name of items){const key=id+'|'+name;rows[key]||={category:id,name,description:id==='music'?'All-time iconic song':'All-time iconic film'};}
process.stdout.write(JSON.stringify(rows));
