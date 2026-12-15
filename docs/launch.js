/* Public result sharing. Never include room links, player names, or custom labels. */
'use strict';
(function () {
  const base='https://draftroomgames.github.io/';
  function shareData(d) {
    if(d.shareKind==='ranking') {
      const count=Number(d.shareCount), score=Number(d.shareScore);
      if(!['music','movies'].includes(d.shareCategory)||!Number.isInteger(count)||count<3||count>20||!Number.isFinite(score)||score<0||score>100)return null;
      const day=/^\d{4}-\d{2}-\d{2}$/.test(d.shareDay||'')&&count===10?d.shareDay:null;
      return {title:'DraftRoom · Blind rankings',text:'I scored '+score.toFixed(1)+'/100 ranking '+count+' iconic '+(d.shareCategory==='music'?'songs':'movies')+(day?' in DraftRoom’s daily challenge ('+day+' UTC).':' in DraftRoom.')+' Can you beat it?',url:base+'blind-ranking.html'+(day?'#daily':'')};
    }
    if(d.shareKind==='auction') {
      const total=Number(d.shareTotal), rank=Number(d.shareRank);
      if(!Number.isInteger(total)||total<2||total>12||!Number.isInteger(rank)||rank<0||rank>total)return null;
      const label=d.shareCategory||'Auction';
      return {title:'DraftRoom · Live auctions',text:(rank?'I placed #'+rank+' of '+total:'I finished a '+total+'-player auction')+' in DraftRoom ('+label+'). Draft your own team!',url:base};
    }
    return null;
  }
  function cardData(d){
    const share=shareData(d);if(!share)return null;
    if(d.shareKind==='ranking')return {heading:share.url.endsWith('#daily')?'DAILY BLIND RANKING':'BLIND RANKING',value:Number(d.shareScore).toFixed(1),unit:'/ 100',detail:Number(d.shareCount)+' ICONIC '+(d.shareCategory==='music'?'SONGS':'MOVIES'),date:/^\d{4}-\d{2}-\d{2}$/.test(d.shareDay||'')&&Number(d.shareCount)===10?d.shareDay+' UTC':'',url:'draftroomgames.github.io'};
    return {heading:'LIVE AUCTION',value:Number(d.shareRank)?'#'+Number(d.shareRank):'FINISHED',unit:Number(d.shareRank)?'OF '+Number(d.shareTotal):'',detail:Number(d.shareTotal)+'-PLAYER DRAFT',date:'',url:'draftroomgames.github.io'};
  }
  function drawCard(canvas,d){
    const card=cardData(d);if(!card)return false;
    canvas.width=1200;canvas.height=630;
    const c=canvas.getContext('2d');if(!c)return false;
    c.fillStyle='#f3efe5';c.fillRect(0,0,1200,630);
    c.strokeStyle='#1a1a1a';c.lineWidth=3;c.strokeRect(34,34,1132,562);
    c.fillStyle='#c84b31';c.fillRect(67,67,84,66);
    c.font='bold 38px Georgia';c.fillStyle='#fff7e6';c.fillText('DR',76,114);
    c.fillStyle='#1a1a1a';c.font='bold 44px Georgia';c.fillText('DraftRoom',170,113);
    c.fillStyle='#1a1a1a';c.fillRect(67,155,1066,2);
    c.font='bold 24px monospace';c.fillText(card.heading,68,206);
    if(card.date){c.textAlign='right';c.fillText(card.date,1132,206);c.textAlign='left';}
    c.fillStyle='#c84b31';c.font='bold '+(card.value.length>5?'110':'168')+'px Georgia';c.fillText(card.value,65,395);
    const w=c.measureText(card.value).width;
    c.fillStyle='#1a1a1a';c.font='bold 38px monospace';c.fillText(card.unit,85+w,390);
    c.fillStyle='#e6c568';c.fillRect(67,435,1066,64);
    c.fillStyle='#1a1a1a';c.font='bold 27px monospace';c.fillText(card.detail,89,476);
    c.font='24px monospace';c.fillText(card.url,68,555);
    c.textAlign='right';c.fillText('PLAY FREE',1132,555);c.textAlign='left';
    return true;
  }
  if(typeof module!=='undefined'&&module.exports)module.exports={shareData,cardData,drawCard};
  if(typeof document==='undefined')return;
  document.addEventListener('click',async e=>{
    const button=e.target.closest('button[data-share-kind]');
    if(!button)return;
    const data=shareData(button.dataset);
    if(!data)return;
    const status=button.parentElement.querySelector('[role="status"]');
    if(button.dataset.shareCard==='true'){
      try{
        const canvas=document.createElement('canvas');
        if(!drawCard(canvas,button.dataset))throw Error('Canvas unavailable');
        const blob=await new Promise(resolve=>canvas.toBlob(resolve,'image/png'));
        if(!blob)throw Error('PNG unavailable');
        const url=URL.createObjectURL(blob), a=document.createElement('a');
        a.href=url;a.download='draftroom-result.png';document.body.append(a);a.click();a.remove();
        setTimeout(()=>URL.revokeObjectURL(url),30000);
        if(status)status.textContent='Result card saved.';
      }catch(_){if(status)status.textContent='Could not save card. Try Share result instead.';}
      return;
    }
    const message=data.text+'\n'+data.url;
    try {
      if(typeof navigator.share==='function') {
        try {await navigator.share(data);return;}
        catch(err){if(err.name==='AbortError')return;}
      }
      if(navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(message);
        if(status)status.textContent='Result copied!';
        return;
      }
    } catch(_) { /* Clipboard permission may be unavailable. */ }
    window.prompt('Copy your result:',message);
  });
})();
