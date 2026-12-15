"""New item-specific editorial artwork, using original vector primitives only.
Properties and setups are imagined design concepts, not actual listings.
"""
import importlib.util, json, hashlib, re, math, html
from pathlib import Path
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('artbase',HERE/'build-entertainment-art.py')
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
ROOT=HERE.parent
rows=json.loads((ROOT/'docs/artwork-licenses.json').read_text())
p=HERE/'original-concepts.json';records=json.loads(p.read_text())
# Exact catalog order is checked against the frozen names provided in this manifest.
mapping={}
def add(cat,lines):
 for line in lines.strip().splitlines():
  name,kind,pal,subject=line.split('|',3)
  key=cat+'|'+name
  if key in mapping or key not in rows:raise ValueError(key)
  mapping[key]=(kind,pal,subject)
class Scene(base.Card):
 def custom(self,cat):
  r=self.r;n=self.name.lower();a,b,c=self.mid,self.ac,self.hi
  if cat=='properties':
   # Layered location-specific landscape and a rendered architectural elevation.
   if re.search('mountain|alps|ski|alpine|banff|whistler|chalet|tahoe|patagonia|dolomites|aspen|jackson',n):self.mountain(True)
   elif re.search('sea|ocean|beach|waterfront|island|coast|harbour|harbor|lake|fjord|canal|overwater|riviera|bosphorus|adriatic',n):self.water();self.ridge(192,76,a,65,.84)
   elif re.search('vineyard|garden|forest|jungle|bamboo|courtyard|finca|winelands',n):self.forest()
   elif re.search('penthouse|skyline|city|rooftop|townhouse|brownstone|tokyo|paris|hong kong|historic|london|chicago',n):self.city()
   else:self.ridge(310,96,a,55,.78)
   self.rect(104,350,540,16,a,c,1)
   width=r.randrange(335,456);x=(720-width)/2;y=r.randrange(131,186);h=340-y
   self.rect(x,y,width,h,self.bg,c,1.8)
   if re.search('chalet|cabin|cottage|lodge|estate|château|villa|finca|hanok',n):
    rise=72 if re.search('chalet|cabin|cottage|lodge|ski',n) else 34
    self.poly([(x-16,y),(360,y-rise),(x+width+16,y)],a,c,1.6)
   else:self.rect(x-10,y-13,width+20,15,a,c,1.3)
   floors=2 if h>166 else 1;columns=4 if width>390 else 3
   for floor in range(floors):
    wy=y+16+floor*(h-20)/floors
    for i in range(columns):
     wx=x+15+i*(width-25)/columns;ww=(width-25)/columns-12;wh=(h-25)/floors-15
     self.rect(wx,wy,ww,wh,b,c,1,.77)
     self.poly([(wx,wy),(wx+ww*.55,wy),(wx,wy+wh*.65)],c,op=.22)
     self.line([(wx+ww*.5,wy),(wx+ww*.5,wy+wh)],self.bg,2)
   if re.search('pool|villa|oceanfront|beach|resort|mansion',n):
    self.poly([(190,355),(532,355),(590,384),(119,384)],b,c,1.2,.83)
    self.line([(155,375),(560,375)],c,1.6,.62)
   if re.search('garden|courtyard|jungle|bamboo|vineyard|estate|hillside',n):
    for tx in (92,626):
     self.rect(tx-4,263,8,87,a);self.ellipse(tx,245,29,56,b,c,.8,.96)
  elif cat=='activities':
   # Dedicated activity vignettes; independent objects rather than official venue imagery.
   if 'train' in n:
    self.mountain(True);self.path('M0 352 Q332 216 720 321',stroke=self.bg,w=35);self.path('M0 352 Q332 216 720 321',stroke=c,w=3)
    for i in range(5):
     x=113+i*101;y=249+int((i-2)**2*5)
     self.rect(x,y,95,49,b,c,1.5,1,5)
     for j in range(3):self.rect(x+10+j*26,y+7,21,23,self.bg,c,.9)
     for q in (x+18,x+78):self.circle(q,y+50,8,self.bg,c,1)
   elif re.search('safari|wildlife|zoo',n):
    self.ridge(218,71,a,88,.7);self.circle(520,93,48,c,op=.85)
    self.path('M0 300 Q180 250 360 296 T720 283 V387 H0Z',b,op=.6)
    # Original generic giraffe silhouette, not a copyrighted mascot.
    self.ellipse(350,260,63,28,self.bg)
    self.poly([(381,250),(406,120),(426,120),(412,262)],self.bg)
    self.ellipse(430,122,24,12,self.bg)
    for x in (308,333,383,403):self.line([(x,272),(x-5,348)],self.bg,8)
    for x in (417,428):self.line([(x,116),(x+2,101)],self.bg,4)
    for i in range(9):self.circle(312+i*11,253+r.randrange(-9,12),4,b,op=.85)
    for x in (125,600):self.line([(x,345),(x-10,220)],self.bg,10);self.ellipse(x-10,221,58,15,self.bg)
   elif 'pasta' in n:
    self.circle(360,195,137,a,c,3);self.circle(360,195,118,self.bg,c,1.5)
    for i in range(24):
     x=360+r.randrange(-83,84);y=195+r.randrange(-79,80)
     self.path(f'M{x-17} {y} q18 -22 36 0 t-26 14',stroke=c if i%3 else b,w=4.2,op=.86)
    for i in range(8):self.ellipse(300+r.randrange(120),138+r.randrange(105),7,3,'#6b9a6f',rot=r.randrange(180))
   elif re.search('basketball|nba finals|courtside',n):
    self.rect(68,63,584,275,a,c,1.2);self.rect(92,87,536,227,'none',c,2)
    self.line([(360,87),(360,314)],c,2);self.circle(360,200,48,'none',c,2)
    for x in (92,530):
     self.rect(x,141,98,118,'none',c,1.5)
    self.circle(483,189,31,'#c86f36',c,2);self.line([(453,189),(513,189)],self.bg,2);self.path('M483 158 Q458 189 483 220 M483 158 Q508 189 483 220',stroke=self.bg,w=2)
   else:super().scenery()
  elif cat=='gaming_setups':
   # Adjustable room, screens, desk geometry and independent familiar peripherals.
   if 'white' in n:self.mid='#dce2e5';self.ac='#7c96a6';self.hi='#f7f0e1';a,b,c=self.mid,self.ac,self.hi
   self.rect(0,0,720,387,self.bg);self.glow(360,148,310)
   self.rect(22,22,676,338,a,c,1.2,.38)
   if re.search('sunlit|sunset|mountain|coastal|window|panoramic|cabin|balcony|tatami',n):
    self.rect(42,35,200,180,self.bg,c,2);self.circle(183,76,23,c,op=.84)
    self.poly([(42,196),(102,103),(142,157),(191,117),(242,191),(242,215),(42,215)],b,c,1,.85)
   if re.search('cyberpunk|neon|rgb|spaceship|star ceiling',n):
    for i in range(6):self.line([(26,44+i*35),(65,22+i*35),(695,22+i*35)],b,3,.65)
   if re.search('bookshelf|library|retro|arcade|handheld|pinball',n):
    self.rect(30,44,144,181,self.bg,c,1.4)
    for y in (95,150,205):
     self.line([(36,y),(166,y)],c,2)
     for x in range(40,160,14):self.rect(x,y-r.randrange(22,42),9,r.randrange(12,22),b,c,.6)
   count=3 if 'triple' in n else 2 if re.search('dual|duo|double',n) else 1
   if re.search('four-seat|four-player',n):count=4
   if re.search('three-seat',n):count=3
   sw=435/count-10 if count>1 else 360 if re.search('wide|ultrawide|theater|projector|console|cinematic',n) else 245
   sh=155 if 'portrait' in n or 'vertical' in n else 115
   for i in range(count):
    xx=360-(sw*count+10*(count-1))/2+i*(sw+10);yy=66 if sh>140 else 105
    self.rect(xx-6,yy-6,sw+12,sh+12,self.bg,c,1.6,1,5)
    self.rect(xx,yy,sw,sh,b,c,.7,.42,2)
    self.path(f'M{xx} {yy+sh-10} l{sw*.52} {-sh*.68} l{sw*.48} {sh*.25}',stroke=c,w=2.2,op=.85)
    self.line([(xx+sw/2,yy+sh),(xx+sw/2,260)],c,3)
   self.poly([(80,256),(638,256),(683,299),(38,299)],a,c,1.8)
   self.rect(74,299,565,15,self.bg,c,1.4)
   for xx in (104,605):self.rect(xx,314,13,65,self.bg,c,1.2)
   if re.search('racing|rally|kart|flight|simulator|cockpit',n):
    self.circle(360,268,33,self.bg,c,3);self.circle(360,268,21,'none',b,4)
    self.line([(339,247),(381,289)],c,4);self.line([(381,247),(339,289)],c,4)
   else:
    self.poly([(259,266),(455,266),(478,286),(237,286)],self.bg,c,1)
    for i in range(12):self.line([(256+i*16,272),(253+i*16,283)],b,1)
    self.ellipse(517,273,12,17,self.bg,c,1.4)
   if re.search('pc|rig|showcase|water-cooled|station|rgb|battlestation',n):
    self.rect(584,130,84,126,self.bg,c,1.4,1,3)
    for yy in (155,196,237):self.circle(626,yy,15,'none',b,3);self.circle(626,yy,5,c)
   if re.search('plants|wood|olive|cozy|sunlit|bookshelf',n):
    self.rect(96,225,35,31,a,c,1)
    for i in range(5):self.ellipse(113+(i-2)*8,208-r.randrange(0,16),7,17,b,c,.8,1,(i-2)*25)
   if 'vr' in n:self.ellipse(358,335,108,32,'none',b,2.2,.75)
 def render(self,category):
  # Use base renderer's static SVG framing, but scene-specific composition.
  save=self.scenery
  self.scenery=lambda:self.custom(category)
  return super().render(category)

# Select palettes and composition by item-specific design descriptors.
for key,row in rows.items():
 cat=row['category'];n=row['name'];t=n.lower()
 if cat=='properties':
  pal='ice' if re.search('mountain|snow|alps|ski|alpine|nordic|whistler|banff',t) else 'ocean' if re.search('ocean|beach|water|lake|coast|island|harbour|fjord',t) else 'forest' if re.search('garden|jungle|vineyard|bamboo|courtyard',t) else 'copper'
  mapping[key]=('house',pal,'Imagined architectural concept')
 elif cat=='gaming_setups':
  pal='rose' if re.search('pastel|cozy|pink',t) else 'ice' if re.search('white|minimalist|coastal|oled',t) else 'forest' if re.search('wood|olive|plants|tatami|cabin',t) else 'violet' if re.search('rgb|cyberpunk|neon|space',t) else 'ink'
  mapping[key]=('house',pal,'Imagined room and equipment layout')
# Activity art focuses on the actual activity type, not an invented attraction or trademark.
for key,row in rows.items():
 if row['category']!='activities':continue
 n=row['name'].lower()
 options=[
  ('yacht|cruise|gondola|harbor|harbour','ship','ocean','Time on the water'),
  ('wildlife|safari|zoo','forest','gold','Wildlife and natural habitat'),
  ('concert|festival|broadway|musical|show','sound','violet','Stage lighting and live entertainment'),
  ('basketball|world cup|super bowl|champions league|wimbledon|olympic','sport','forest','Live sporting event'),
  ('formula 1|grand prix','track','ember','A motorsport circuit'),
  ('train','track','ice','A scenic journey through the mountains'),
  ('ancient|pyramids|colosseum|mosque|museum|louvre','temple','sand','Architectural heritage'),
  ('culinary|chef|dinner|buffet|pasta|sushi|chocolate|dessert','kitchen','copper','Culinary experience'),
  ('island|beach|bungalow|maldives','island','ocean','Tropical waters and shoreline'),
  ('northern lights|stargazing','observatory','ice','Night skies and celestial light'),
  ('aquarium|reef','waves','ocean','Underwater exploration'),
  ('garden|cherry blossom','petals','rose','Seasonal flowering garden'),
  ('canyon|alps|mountain|banff','mountains','ice','A mountain landscape'),
  ('theme park|disney|universal|nintendo|warner|magic kingdom','track','gold','Amusement park adventure'),
  ('spa|chalet|villa','house','forest','A peaceful retreat'),
  ('escape room','maze','ink','An intricate puzzle'),
  ('vr arcade','portals','violet','Immersive virtual space'),
  ('movie theater','beam','rose','Light from a cinema projection'),
  ('fireworks|new year','flame','ember','Night-sky celebration'),
  ('photography','hills','gold','A scenic landscape'),
  ('skyline|times square|dubai|eiffel|sphere','city','gold','An illuminated city skyline'),
  ('luau','island','gold','A tropical evening gathering'),
  ('studio tour','machine','ink','A production studio')
 ]
 for pattern,kind,pal,subject in options:
  if re.search(pattern,n):break
 else:kind,pal,subject='city','gold','A special day out'
 mapping[key]=(kind,pal,subject)
for key,(kind,pal,subject) in mapping.items():
 row=rows[key]
 if row['status']=='verified-third-party' or (key in records and records[key].get('source')!='tools/build-extra-art.py'):continue
 category,name=key.split('|',1)
 asset=hashlib.sha256((key+'|editorial-svg54').encode()).hexdigest()[:20]+'.svg'
 C=Scene if category in ('properties','gaming_setups') or category=='activities' and re.search('train|wildlife|safari|zoo|pasta|basketball|nba finals|courtside',name.lower()) else base.Card
 (ROOT/'docs/artwork'/asset).write_text(C(name,kind,pal,subject).render(category))
 records[key]={'asset':asset,'creator':'DraftRoom / original editorial vector illustration','license':'Original programmatic artwork; no third-party source artwork','source':'tools/build-extra-art.py','evidence':'Item-specific thematic subject and independent procedural SVG primitives; no image model, reference images, official art, character likenesses or logos.','creationPromptSummary':subject,'verificationDate':'2026-12-14','rightsNotes':'Nonofficial thematic art; imagined designs do not represent an actual property or branded product.'}
p.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
print('New artwork records:',sum(x.get('source')=='tools/build-extra-art.py' for x in records.values()))
