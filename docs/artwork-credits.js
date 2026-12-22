'use strict';
(async()=>{
 const list=document.getElementById('art-credits-list'),search=document.getElementById('art-credits-search'),count=document.getElementById('art-credits-count'),more=document.getElementById('art-credits-more');
 if(!list||!search||!count||!more)return;
 function node(tag,txt){const n=document.createElement(tag);if(txt!=null)n.textContent=txt;return n;}
 function link(text,url){const a=node('a',text);if(!/^https:\/\/(?:commons\.wikimedia\.org|creativecommons\.org)\//.test(url||''))return node('span',text);a.href=url;a.rel='noopener noreferrer';return a;}
 try{
  const response=await fetch('./artwork-credits-data.json?v=59',{credentials:'same-origin'});if(!response.ok)throw Error('Credits unavailable');
  const data=await response.json();
  let limit=36;
  function render(){
   const q=search.value.trim().toLowerCase();
   const matches=data.assets.filter(r=>!q||[r.creator,r.license,r.sourceTitle,...r.uses.map(u=>u.name+' '+u.category)].join(' ').toLowerCase().includes(q));
   count.textContent=q?`${matches.length} matching source files`:`${data.statistics['verified-third-party'].toLocaleString()} licensed item images · ${data.statistics.original.toLocaleString()} original item images · ${matches.length.toLocaleString()} distinct licensed files`;
   list.replaceChildren(...matches.slice(0,limit).map(r=>{
    const card=node('article');card.className='art-credit';
    const img=node('img');img.src='./artwork/'+r.asset;img.alt='';img.loading='lazy';img.decoding='async';card.append(img);
    const text=node('div');text.append(node('strong',r.uses[0].name),node('p',r.creator+' · '+r.license));const links=node('p');
    links.append(link('Original file',r.source),document.createTextNode(' · '),link('License',r.licenseUrl));
    if(r.sourceRevision)links.append(document.createTextNode(' · '),link('Verified revision',r.sourceRevision));
    text.append(links,node('small','Resized/converted to WebP; modified CC BY-SA assets retain their license. '+(r.rightsNotes||'')));
    if(r.sourceCredit)text.append(node('small','Source credit: '+r.sourceCredit));
    if(r.uses.length>1){const details=node('details');details.append(node('summary',r.uses.length+' item associations'),node('p',r.uses.map(u=>u.name+' ('+u.category.replaceAll('_',' ')+')').join(' · ')));text.append(details);}
    card.append(text);return card;
   }));
   more.hidden=matches.length<=limit;
  }
  search.addEventListener('input',()=>{limit=36;render();});more.addEventListener('click',()=>{limit+=36;render();});render();
 }catch{count.textContent='The full attribution inventory is available using the JSON link below.';more.hidden=true;}
})();
