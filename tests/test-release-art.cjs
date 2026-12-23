const assert=require('node:assert/strict');
global.window=global;
require('../docs/artwork-index');require('../docs/release-images');require('../docs/images');
const r=DraftReleaseArt, seen=new Set();
for(const key in DraftArtwork){
 const [c,n]=key.split('|'),src=DraftImages.url(c,n);
 if(!src.startsWith('./')){
  assert(c==='movies'||c.startsWith('music'));
  assert.equal(new URL(src).origin,'https://upload.wikimedia.org');
  assert.equal(src,r.items[n][0]);seen.add(n);
 }
}
assert.equal(seen.size,Object.keys(r.items).length);
const m='The Imitation Game',local='./artwork/'+DraftArtwork['movies|'+m];
assert.equal(DraftImages.url('custom',m),null);
r.enabled=false;assert.equal(DraftImages.url('movies',m),local);
r.enabled=true;const img={src:DraftImages.url('movies',m),getAttribute(){return this.src}};
assert(img.src.includes('The_Imitation_Game'));assert(DraftImages.recover(img,'movies',m));assert.equal(img.src,local);assert.equal(DraftImages.url('movies',m),local);
console.log('PASS external release art, fallback and rollback',seen.size);
