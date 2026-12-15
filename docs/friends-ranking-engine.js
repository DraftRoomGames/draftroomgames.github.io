'use strict';
(() => {
 const E=window.BlindRankingEngine, pools=window.DraftDailyPools;
 const parse=code=>{const m=/^fr1-(music|movies)-(3|4|5|6|7|8|9|10|11|12|13|14|15|16|17|18|19|20)-([a-f0-9]{32})$/.exec(code||'');return m?{code,category:m[1],count:Number(m[2])}:null;};
 function randomId(){return Array.from(crypto.getRandomValues(new Uint8Array(16)),v=>v.toString(16).padStart(2,'0')).join('');}
 function make(category,count){const code='fr1-'+category+'-'+count+'-'+randomId();if(!parse(code))throw Error('Invalid challenge settings');return code;}
 function next(c,seen){const options=pools[c.category].filter(n=>!seen.includes(n));let h=2166136261;for(const char of c.code+'|'+seen.length)h=Math.imul(h^char.charCodeAt(0),16777619)>>>0;h^=h>>>16;h=Math.imul(h,0x85ebca6b);h^=h>>>13;h=Math.imul(h,0xc2b2ae35);h^=h>>>16;return options[(h>>>0)%options.length];}
 function reveal(c,g){if(g.slots.every(Boolean))return {...g,current:null};const current=next(c,g.seen);return {...g,current,seen:[...g.seen,current]};}
 function start(code){const c=parse(code);if(!c)throw Error('Invalid challenge');return reveal(c,E.start(c.category,c.count));}
 function restore(code,raw){const c=parse(code);if(!c||!raw||raw.category!==c.category||raw.count!==c.count||!Array.isArray(raw.seen))return null;const g=E.restore({game:raw}).game;if(!g||g.seen.length!==g.slots.filter(Boolean).length+(g.current?1:0))return null;const expected=[];for(let i=0;i<g.seen.length;i++)expected.push(next(c,expected));const placed=expected.slice(0,g.slots.filter(Boolean).length);if(g.seen.some((n,i)=>n!==expected[i])||g.current&&g.current!==expected.at(-1)||g.slots.some(n=>n&&!placed.includes(n)))return null;return g;}
 function place(code,g,rank){const c=parse(code);g=restore(code,g);if(!g||!g.current||!Number.isInteger(rank)||rank<0||rank>=c.count||g.slots[rank]!==null)throw Error('That rank is unavailable');const slots=g.slots.slice();slots[rank]=g.current;return reveal(c,{...g,slots,current:null});}
 function result(code,g,id){g=restore(code,g);if(!g||g.current||!/^[a-f0-9]{32}$/.test(id))throw Error('Complete your list first');return code+'.'+id+'.'+g.slots.map(n=>g.seen.indexOf(n).toString(36)).join('');}
 function readResult(code,packet){const c=parse(code);if(!c||typeof packet!=='string'||packet.length>145)return null;const [challenge,id,order,...rest]=packet.trim().split('.');if(rest.length||challenge!==code||!/^[a-f0-9]{32}$/.test(id)||!order||order.length!==c.count||!/^[0-9a-j]+$/.test(order))return null;const ranks=Array.from(order,n=>parseInt(n,36));if(new Set(ranks).size!==c.count||ranks.some(n=>n>=c.count))return null;const seen=[];for(let i=0;i<c.count;i++)seen.push(next(c,seen));const g={...E.start(c.category,c.count),seen,slots:ranks.map(n=>seen[n]),current:null};return {id,packet:packet.trim(),score:E.score(g).score};}
 window.DraftFriends={parse,make,randomId,start,restore,place,result,readResult};
})();
