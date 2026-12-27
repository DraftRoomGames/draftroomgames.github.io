'use strict';
(()=>{
  function compact(){
    const copy=document.querySelector('#app > .hero .hero-copy');
    if(copy&&!copy.querySelector('#front')){
      copy.append(document.getElementById('start-options').content.cloneNode(true));
      const ticket=document.querySelector('.hero-ticket');
      if(ticket){
        ticket.querySelector('.ticket-bottom').textContent='CREDITS PER TEAM';
        ticket.querySelector('.ticket-stub').textContent='BID / PASS / REVEAL';
        ticket.setAttribute('aria-label','Demo auction. Both teams start with 20 credits. You bid 14 and the CPU counters at 15.');
      }
    }
    const create=document.getElementById('create');
    if(!create||create.querySelector('.quick-options'))return;
    const first=create.querySelector(':scope > .settings-grid'),last=create.querySelector(':scope > [data-finale]');
    if(!first||!last)return;
    const fields=[...create.children],group=document.createElement('details');
    group.className='quick-options';
    group.innerHTML='<summary>Game settings · players, credits & rules</summary>';
    first.before(group);
    group.append(...fields.slice(fields.indexOf(first),fields.indexOf(last)+1));
    group.addEventListener('invalid',()=>group.open=true,true);
  }
  new MutationObserver(compact).observe(document.getElementById('app'),{childList:true});
  compact();
  document.getElementById('app').addEventListener('click',event=>{
    if(event.target.closest('[href="#create"]')){
      event.preventDefault();
      const form=document.getElementById('create');
      form?.scrollIntoView();form?.elements.name.focus({preventScroll:true});
    }
  });
})();
