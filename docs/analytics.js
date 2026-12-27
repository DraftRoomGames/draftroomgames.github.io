/* Public page / solo screen views only; never send room invites or private game data. */
'use strict';
(function () {
  const host='draftroomgames.github.io';
  const paths=new Set(['/quick.html','/quick-rematch.html','/quick-result.html','/','/index.html','/blind-ranking.html','/about.html','/privacy.html','/blind-rank-songs.html','/blind-rank-movies.html','/song-auction.html','/movie-auction.html','/basketball-draft.html','/daily-challenge.html','/ranking-play.html','/ranking-replay.html','/ranking-result.html','/daily-play.html','/daily-result.html']);
  function eligible(loc) {
    return loc.protocol==='https:'&&loc.hostname===host&&paths.has(loc.pathname)&&!loc.search&&!loc.hash;
  }
  if(typeof module!=='undefined'&&module.exports)module.exports={eligible};
  if(typeof document==='undefined'||typeof location==='undefined'||!eligible(location))return;
  // Skip restored multiplayer sessions, even when the address has no room parameter.
  try {if((sessionStorage.getItem('draft-room-v7-session')||sessionStorage.getItem('draft-room-public-v1-session')))return;} catch (_) {return;}
  const screenPaths={'/quick.html':'quickPlay','/quick-rematch.html':'quickReplay','/quick-result.html':'quickDone','/ranking-play.html':'play','/ranking-replay.html':'play','/ranking-result.html':'complete','/daily-play.html':'dailyStart','/daily-result.html':'dailyComplete'};
  if(screenPaths[location.pathname]&&document.getElementById('rank-app')?.dataset.screen!==screenPaths[location.pathname])return;
  const script=document.createElement('script');
  script.type='module';
  script.src='https://static.cloudflareinsights.com/beacon.min.js';
  script.setAttribute('data-cf-beacon',JSON.stringify({token:'1cbda6ad22d74dd09bb12d8bcbdb5937',spa:false}));
  script.referrerPolicy='no-referrer';
  document.head.appendChild(script);
})();
