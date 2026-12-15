'use strict';
// Fail closed. Built-in photos and illustrations are local, audited files only.
// No Wikipedia, poster, album-cover, trademark, image-search or network fallback.
window.DraftImages=(()=>{
 function url(category,name){
  const file=window.DraftArtwork?.[category+'|'+name];
  return typeof file==='string'&&/^(?:[a-f0-9]{20}\.(?:webp|svg)|verified-[a-z0-9-]+\.webp)$/.test(file)?'./artwork/'+file:null;
 }
 function show(el,category,name,desc='',compact=false){
  if(!el||!name)return;
  const src=url(category,name);
  if(src){const img=document.createElement('img');img.alt='Artwork for '+name;img.decoding='async';if(compact)img.loading='lazy';img.src=src;img.referrerPolicy='no-referrer';el.replaceChildren(img);el.hidden=false;return;}
  // Host-created categories are not built-in assets. Never send their private text to image services.
  const card=document.createElement('div');card.className='art-card art-custom'+(compact?' compact':'');
  const label=document.createElement('strong');label.textContent=name;const detail=document.createElement('span');detail.textContent=desc||'Custom item';card.append(label,detail);el.replaceChildren(card);el.hidden=false;
 }
 return {url,show};
})();
