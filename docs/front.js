'use strict';
(()=>{
  function compact(){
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
  document.getElementById('front').addEventListener('click',event=>{
    if(event.target.closest('[href="#create"]')){
      event.preventDefault();
      const form=document.getElementById('create');
      form?.scrollIntoView();form?.elements.name.focus({preventScroll:true});
    }
  });
})();
