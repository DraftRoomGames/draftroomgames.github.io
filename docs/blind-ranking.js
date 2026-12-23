'use strict';
(() => {
  const E=window.BlindRankingEngine, D=window.DraftDaily, DR=window.DraftDailyResults, routes=window.DraftRankingRoutes, root=document.getElementById('rank-app');
  const categories={music:'All-time iconic songs',movies:'All-time iconic movies'};
  let data; try{data=E.restore(JSON.parse(localStorage.getItem(E.key)||'null'));}catch(_){data=E.restore(null);}
  let storageOK=true, busy=false, daily={}, activeDay=null, scores={}, replay=false;
  try{localStorage.getItem(D.key);}catch(_){storageOK=false;}
  try {
    const saved=JSON.parse(localStorage.getItem(D.key)||'null');
    Object.entries(saved?.rounds||{}).forEach(([day,raw])=>{const g=D.restore(day,raw);if(g)daily[day]=g;});
    if(daily[saved?.activeDay])activeDay=saved.activeDay;
  } catch(_) {}
  try{scores=DR.clean(JSON.parse(localStorage.getItem(DR.key)||'{}'),D.dateKey());replay=sessionStorage.getItem('draftroom-ranking-replay')==='1';}catch(_){}
  const setReplay=v=>{replay=v;try{sessionStorage.setItem('draftroom-ranking-replay',v?'1':'0');}catch(_){}};
  function go(screen){
    if(screen==='setup'){try{sessionStorage.setItem('draftroom-ranking-setup','1');}catch(_){storageOK=false;}}
    if(!routes.navigate(screen,storageOK)){if(screen==='setup'){try{sessionStorage.removeItem('draftroom-ranking-setup');}catch(_){}renderSetup();}else render();root.scrollIntoView({block:'start'});}
  }
  const active=()=>activeDay?daily[activeDay]:data.game;
  function storeDaily(){
    try{localStorage.setItem(D.key,JSON.stringify({rounds:daily,activeDay}));}catch(_){storageOK=false;}
  }
  // Keep recent results and up to 30 days of unfinished rounds. Normal rankings retain their own history.
  const today=()=>D.dateKey();
  for(const [day,g] of Object.entries(daily))if(g.current===null&&day<=today()&&!Object.hasOwn(scores,day))scores[day]=Number(E.score(g).score.toFixed(1));
  try{localStorage.setItem(DR.key,JSON.stringify(scores));}catch(_){}
  for(const day of Object.keys(daily))if(day!==activeDay&&Date.parse(today())-Date.parse(day)>(daily[day].current===null?7:30)*86400000)delete daily[day];
  const dailyLink=location.hash==='#daily', categoryLink=['#songs','#movies'].includes(location.hash);
  if(dailyLink||categoryLink){activeDay=null;storeDaily();if(categoryLink)data.category=location.hash==='#songs'?'music':'movies';history.replaceState(null,'',location.pathname+location.search);}
  const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const store=()=>{try{localStorage.setItem(E.key,JSON.stringify(data));}catch(_){storageOK=false;}};
  const items=id=>new Map(E.catalog(id).map(x=>[x.name,x]));
  function update(game){if(activeDay){daily[activeDay]=game;storeDaily();return;}data.game=game;data.history[game.category]=game.seen.slice();store();}
  function art(name,category){
    const src=window.DraftImages.url(category,name);
    return src?'<img referrerpolicy="no-referrer" src="'+esc(src)+'" alt="Artwork for '+esc(name)+'" decoding="async">':'<span class="br-art-fallback" aria-label="Illustration unavailable">Artwork unavailable</span>';
  }
  function warning(){return storageOK?'':'<p class="br-warning" role="status">Browser storage is unavailable. Your current round works, but progress and replay history may not survive a refresh.</p>';}
  function title(name,cat){if(cat==='music'){const [song,...artist]=name.split(' — ');return '<strong>'+esc(song)+'</strong><small>'+esc(artist.join(' — '))+'</small>';}return '<strong>'+esc(name)+'</strong>';}
  function dailyHtml(){
    const stats=DR.stats(scores,today());
    const day=today(), g=daily[day], label=g?(g.current?'Resume challenge':'View today’s result'):'Play daily challenge';
    const old=Object.keys(daily).filter(x=>x!==day&&daily[x].current!==null).sort().reverse()[0];
    return '<section class="br-daily" id="daily"><div><span class="br-kicker">Daily challenge · '+esc(day)+' UTC</span><h2>'+esc(categories[D.category(day)])+'</h2><p>10 ranks. Same draw for everyone. One saved attempt per browser; no account required.</p>'+ (stats.played?'<div class="br-daily-stats"><span><b>'+stats.streak+'</b> day streak</span><span><b>'+stats.played+'</b> completed</span></div>':'') +'</div><div class="br-daily-actions"><button type="button" class="br-primary" id="br-daily">'+label+' →</button>'+(old?'<button type="button" class="br-secondary" data-old-day="'+esc(old)+'">Resume '+esc(old)+'</button>':'')+'</div></section>';
  }
  function renderSetup(){
    root.dataset.screen='setup';
    root.innerHTML='<section class="br-intro"><div><span class="br-kicker">Solo game</span><h1>Rank it.<br><em>Then live with it.</em></h1><p>One item at a time. Place it anywhere on your list — but once it’s locked, there’s no going back.</p></div><div class="br-sample" aria-hidden="true"><span>01</span><b>?</b><span>02</span><b>?</b><span>03</span><b>?</b></div></section>'+dailyHtml()+'<section class="br-setup"><form id="br-settings"><h2>Set up your ranking</h2>'+(data.game?'<button type="button" id="br-resume" class="br-secondary">Resume regular round →</button>':'')+'<fieldset><legend>Category</legend><div class="br-categories">'+Object.entries(categories).map(([id,label])=>'<label class="br-category"><input type="radio" name="category" value="'+id+'" '+(data.category===id?'checked':'')+'><span><b>'+esc(label)+'</b><small>'+E.catalog(id).length+' hand-picked items</small></span></label>').join('')+'</div></fieldset><label for="br-count">Number of ranks</label><div class="br-counter"><button type="button" id="br-minus" aria-label="Fewer ranks">−</button><input id="br-count" type="number" min="3" max="20" value="'+data.count+'" required><button type="button" id="br-plus" aria-label="More ranks">+</button></div><p class="sub">3–20 items · 10 is the default</p><button type="submit" class="br-primary">Start ranking →</button></form><aside class="br-how"><h2>How to play</h2><ol><li>See one randomly drawn item.</li><li>Choose any empty rank, with #1 as best.</li><li>Repeat until the list is full. Ranks cannot move.</li><li>Get an overall score for how well your list works as a whole, with room for personal taste.</li></ol><p>Items won’t repeat across rounds in this browser until their category’s pool is exhausted.</p><p><a href="./friends-ranking.html">Play with friends →</a><br>Share a draw and compare completed scores.</p></aside></section>'+warning();
    const displayedDay=today();
    document.getElementById('br-daily').onclick=()=>{activeDay=displayedDay;const fresh=!daily[activeDay];if(fresh)daily[activeDay]=D.start(activeDay);storeDaily();if(fresh)go('dailyStart');else{render();root.scrollIntoView({block:'start'});}};
    const old=root.querySelector('[data-old-day]');if(old)old.onclick=()=>{activeDay=old.dataset.oldDay;storeDaily();render();root.scrollIntoView({block:'start'});};
    const resume=document.getElementById('br-resume');if(resume)resume.onclick=()=>{activeDay=null;render();};
    const form=document.getElementById('br-settings'), input=document.getElementById('br-count');
    const refresh=()=>{document.getElementById('br-minus').disabled=Number(input.value)<=E.MIN;document.getElementById('br-plus').disabled=Number(input.value)>=E.MAX;};
    document.getElementById('br-minus').onclick=()=>{input.stepDown();refresh();};
    document.getElementById('br-plus').onclick=()=>{input.stepUp();refresh();};input.oninput=refresh;refresh();
    form.onsubmit=e=>{e.preventDefault();if(data.game&&!window.confirm('Replace your regular round? Previously revealed items still count toward replay history.'))return;const cat=form.elements.category.value,n=input.valueAsNumber;if(!Number.isInteger(n)||n<E.MIN||n>E.MAX)return;data.category=cat;data.count=n;update(E.draw(E.start(cat,n,data.history[cat])));const screen=replay?'replay':'start';setReplay(false);go(screen);};
  }
  function renderGame(){
    root.dataset.screen=activeDay?'dailyStart':'play';
    const g=active(), current=g.current, placed=g.slots.filter(Boolean).length, item=items(g.category).get(current);
    root.innerHTML='<div class="br-game-header"><div><span class="br-kicker">'+(activeDay?'Daily · '+esc(activeDay)+' · ':'')+esc(categories[g.category])+'</span><h1>Blind rankings</h1></div><div class="br-progress"><b>'+placed+' / '+g.count+'</b><span>ranks locked</span><progress max="'+g.count+'" value="'+placed+'" aria-label="Ranking progress"></progress></div></div><section class="br-board"><div class="br-current" aria-live="polite"><span class="br-kicker">Item '+(placed+1)+' of '+g.count+'</span><div class="br-art">'+art(current,g.category)+'</div><h2>'+title(current,g.category)+'</h2>'+(g.category==='movies'?'<p class="sub">'+esc(window.DraftImages?.movieDetail?.(current,item.description)??item.description)+'</p>':'')+'<p>Choose an open spot. Your choice is final.</p></div><div class="br-list"><div class="br-list-head"><h2>Your ranking</h2><span class="br-kicker">Best → worst</span></div><ol class="br-slots">'+g.slots.map((name,i)=>'<li>'+(name?'<div class="br-slot filled"><span class="br-number">'+(i+1)+'</span><span class="br-slot-title">'+title(name,g.category)+'</span><span class="br-lock">Locked</span></div>':'<button class="br-slot" type="button" data-rank="'+i+'" aria-label="Place '+esc(current)+' at rank '+(i+1)+'"><span class="br-number">'+(i+1)+'</span><span class="br-empty">Place here</span><span class="br-arrow">→</span></button>')+'</li>').join('')+'</ol></div></section><div class="br-round-actions"><button type="button" class="br-secondary" id="br-abandon">'+(activeDay?'Back to games':'End this round')+'</button></div>'+warning();
    const currentArt=root.querySelector('.br-art img');
    if(currentArt)currentArt.addEventListener('error',()=>{if(window.DraftImages.recover(currentArt,g.category,g.current))return;currentArt.replaceWith(Object.assign(document.createElement('span'),{className:'br-art-fallback',textContent:g.category==='music'?'♫':'▣'}));},{once:true});
    root.querySelectorAll('[data-rank]').forEach(btn=>{btn.onclick=()=>{
      if(busy)return;busy=true;try{const rank=Number(btn.dataset.rank);update(activeDay?D.place(activeDay,active(),rank):E.place(active(),rank));if(active().current===null){if(activeDay){scores[activeDay]=Number(E.score(active()).score.toFixed(1));try{localStorage.setItem(DR.key,JSON.stringify(scores));}catch(_){}}go(activeDay?'dailyComplete':'complete');}else{render();if(window.matchMedia('(max-width: 700px)').matches)document.querySelector('.br-game-header')?.scrollIntoView({block:'start'});}}finally{busy=false;}
    };});
    document.getElementById('br-abandon').onclick=()=>{if(activeDay){activeDay=null;storeDaily();go('setup');return;}if(window.confirm('End this round? Already revealed items will still count toward your no-repeat history.')){data.game=null;setReplay(false);store();go('setup');}};
  }
  function renderResults(){
    root.dataset.screen=activeDay?'dailyComplete':'complete';
    const g=active(), result=E.score(g), rows=result.rows;
    const verdict=result.score>=95?'Excellent list':result.score>=85?'Strong list':result.score>=70?'Solid list':'An uneven list';
    const labels={strong:'Strong',reasonable:'Room to improve',mixed:'Could be stronger'};
    const shareAttrs=' data-share-kind="ranking" data-share-category="'+esc(g.category)+'" data-share-count="'+g.count+'" data-share-score="'+result.score.toFixed(1)+'"'+(activeDay?' data-share-day="'+esc(activeDay)+'"':'');
    const comparison=activeDay?'<section class="br-compare"><h2>Compare with a friend</h2><p>Share your spoiler-free score. Paste a friend’s result from the same UTC day to compare locally.</p><form id="br-compare"><label for="br-friend-code">Friend’s result or code</label><div><input id="br-friend-code" type="text" maxlength="1000" placeholder="DRD1-…"><button class="br-secondary" type="submit">Compare</button></div><p role="status" id="br-compare-status"></p></form><p class="sub">A casual, self-reported result — not a verified leaderboard.</p></section>':'';
    root.innerHTML='<section class="br-result-hero"><div><span class="br-kicker">Ranking complete · '+(activeDay?'Daily '+esc(activeDay)+' · ':'')+esc(categories[g.category])+'</span><h1>'+verdict+'</h1><p>Judged as a whole, not against a fixed ranking.</p></div><div class="br-score"><strong>'+result.score.toFixed(1)+'</strong><small>/ 100</small></div></section><section class="br-holistic"><div><h2>Your ranking</h2><ol class="br-slots result">'+rows.map(r=>'<li class="br-slot filled"><span class="br-number">'+r.rank+'</span><span class="br-slot-title">'+title(r.name,g.category)+'</span></li>').join('')+'</ol></div><aside class="br-list-review"><h2>Overall assessment</h2>'+(result.overall?'<p class="br-overall-note">'+esc(result.overall)+'</p>':'')+result.feedback.map(f=>'<section class="br-review-section"><div><h3>'+esc(f.label)+'</h3><span class="br-review-label">'+labels[f.level]+'</span></div><p>'+esc(f.text)+'</p></section>').join('')+'<p class="sub">Close calls are welcome. Each placement counts once; consistently backwards lists lose additional points overall.</p></aside></section><div class="result-share"><button type="button" '+shareAttrs+'>Share result</button><button type="button"'+shareAttrs+' data-share-card="true">Share / save card</button><span role="status"></span></div>'+comparison+'<div class="br-replay"><button class="br-primary" id="br-again">'+(activeDay?'Back to games →':'Play again →')+'</button></div>'+warning();
    const compare=document.getElementById('br-compare');if(compare)compare.onsubmit=e=>{e.preventDefault();const score=DR.parse(document.getElementById('br-friend-code').value,activeDay),out=document.getElementById('br-compare-status');if(score===null){out.textContent='Paste one valid result from '+activeDay+' UTC.';return;}const diff=Math.round((result.score-score)*10)/10;out.textContent=diff===0?'It’s a tie!':diff>0?'You lead by '+diff.toFixed(1)+' points.':'Your friend leads by '+(-diff).toFixed(1)+' points.';};
    document.getElementById('br-again').onclick=()=>{if(activeDay){activeDay=null;storeDaily();}else{data.game=null;setReplay(true);store();}go('setup');};
  }
  function render(){if(!active())renderSetup();else if(active().current!==null)renderGame();else renderResults();}
  let toSetup=false;try{toSetup=location.pathname==='/blind-ranking.html'&&sessionStorage.getItem('draftroom-ranking-setup')==='1';sessionStorage.removeItem('draftroom-ranking-setup');}catch(_){}
  if(dailyLink||categoryLink||toSetup)renderSetup();else render();
})();
