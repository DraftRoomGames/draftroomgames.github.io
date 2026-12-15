/* Genuine public screen routes, kept free of any user-specific values. */
'use strict';
(function(){
 const routes=Object.freeze({setup:'/blind-ranking.html',start:'/ranking-play.html',replay:'/ranking-replay.html',complete:'/ranking-result.html',dailyStart:'/daily-play.html',dailyComplete:'/daily-result.html'});
 function path(screen){return Object.hasOwn(routes,screen)?routes[screen]:null;}
 function canNavigate(loc,screen){return !!path(screen)&&Object.values(routes).includes(loc.pathname)&&!loc.search&&!loc.hash&&loc.pathname!==path(screen);}
 function navigate(screen,stored){
  if(stored&&typeof location!=='undefined'&&canNavigate(location,screen)){location.replace(path(screen));return true;}
  return false;
 }
 const api={routes,path,canNavigate,navigate};
 if(typeof module!=='undefined'&&module.exports)module.exports=api;
 if(typeof window!=='undefined')window.DraftRankingRoutes=api;
})();
