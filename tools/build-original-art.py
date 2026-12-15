"""Render self-contained, original DraftRoom editorial illustrations.
No third-party images, logos, likenesses, fonts from network, or random source retrieval.
The two font files used are available under the SIL Open Font License; licenses
are included alongside the source fonts for repeatable development.
"""
from PIL import Image, ImageDraw, ImageFont
import random, hashlib, math, json, subprocess, pathlib, textwrap, re, os
ROOT=pathlib.Path(__file__).resolve().parent.parent
OUT=ROOT/'docs/artwork'; OUT.mkdir(exist_ok=True)
ROWS=json.loads(subprocess.check_output(['node',str(ROOT/'tools/build-art-inventory.cjs')]))
W,H=720,480
FONT=ROOT/'tools/art-fonts'
F=lambda n:ImageFont.truetype(str(FONT/'Fraunces_700Bold.ttf'),n)
M=lambda n:ImageFont.truetype(str(FONT/'DMMono_400Regular.ttf'),n)
palettes=[('#203c43','#7cb3af','#e7c772','#f6ebd3'),('#482a35','#e39b72','#d1b45f','#f9e9d6'),('#263a33','#91aa78','#e6af63','#f5eed5'),('#28344b','#94acc6','#e6bd65','#f9e8d4'),('#613e2d','#d89e6a','#f0c567','#fcf0dd'),('#3a314d','#bba2c9','#e4ae70','#f6ede0'),('#303735','#c8a66b','#a6c4b7','#f6edd8')]
licensed=json.loads((ROOT/'tools/verified-art.json').read_text())
concepts=json.loads((ROOT/'tools/original-concepts.json').read_text()) if (ROOT/'tools/original-concepts.json').exists() else {}
def family(cat,text):
 if cat.startswith('music'):return 'sound'
 if cat in ('movies','tv'):return 'cinema'
 if cat in ('nba','nba_modern','wnba','nfl','soccer','mlb','nhl','tennis','f1','golf'):return cat
 if cat in ('marvel','anime','dc','starwars','pokemon','game_characters','superpowers','mythology'):
  for words,f in [(r'time|speed|time manipulation|clock','time'),(r'water|ice|ocean|frost|aqua','water'),(r'fire|flame|heat|burn|solar','fire'),(r'cosmic|star|space|galaxy|gravity|void|reality','cosmos'),(r'thunder|lightning|electri|storm','storm'),(r'shield|defen|armor|barrier','shield'),(r'magic|sorcer|mystic|telepat|psychic|mind','mystic'),(r'plant|forest|nature|earth|rock','nature')]:
   if re.search(words,text):return f
  return 'power'
 if cat in ('destinations','vacation_all','scenic','resorts','activities','cities','landmarks','parks','properties'):
  for words,f in [(r'beach|island|coast|ocean|yacht|sea|maldives|bora bora|reef','coast'),(r'mountain|alpine|ski|fjord|snow|glacier|hike|canyon|volcano','mountain'),(r'forest|garden|safari|jungle|wildlife|park','nature'),(r'waterfall|river|lake|canal','water'),(r'palace|temple|pyramid|castle|ancient|museum|monument','architecture'),(r'mansion|villa|house|penthouse|estate|cabin','house')]:
   if re.search(words,text):return f
  return 'city'
 if cat in ('foods','fast_food'):
  if re.search('pizza|pie|pancake|crepe|waffle',text):return 'pizza'
  if re.search('burger|sandwich|bun|bao|subway',text):return 'burger'
  if re.search('ice cream|shake|drink|coffee|tea|juice',text):return 'drink'
  if re.search('noodle|pasta|ramen|soup|rice|bowl',text):return 'bowl'
  return 'plate'
 if cat in ('cars','f1'):return 'auto'
 if cat=='gaming_setups':return 'desk'
 if cat=='games':return 'game'
 if cat=='dinosaurs':return 'fossil'
 if cat=='empires':return 'architecture'
 if cat=='flags':return 'banner'
 if cat=='brands':return 'market'
 return 'abstract'
def generate(row,path):
 cat,name,desc=row['category'],row['name'],row['description']
 seed=int(hashlib.sha256((cat+'|'+name).encode()).hexdigest()[:16],16);r=random.Random(seed)
 bg,mid,gold,paper=palettes[seed%len(palettes)]
 im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
 # muted paper frame and offset printing grid, large artwork area
 d.rounded_rectangle((16,16,W-16,H-16),radius=12,outline=mid,width=2)
 d.rectangle((28,27,692,63),fill=paper)
 heading=('MUSIC / '+cat.removeprefix('music').replace('_',' ').upper()).strip(' /') if cat.startswith('music') else cat.replace('_',' ').upper()
 d.text((41,35),heading,font=M(17),fill=bg)
 d.text((675,35),hashlib.sha256(name.encode()).hexdigest()[:5].upper(),font=M(17),fill=bg,anchor='ra')
 # Main illustration arranged with responsive swatches and a unique deterministic composition.
 x,y=365,206; kind=family(cat,(name+' '+desc).lower())
 for i in range(55):
  xx=r.randrange(35,685); yy=r.randrange(75,334)
  if r.random()<.3:d.ellipse((xx,yy,xx+2,yy+2),fill=mid)
 d.ellipse((231,79,499,333),outline=mid,width=2)
 d.arc((205,55,525,357),195,342,fill=gold,width=4)
 def line(pts,fill=paper,width=5):d.line(pts,fill=fill,width=width,joint='curve')
 def ell(bb,fill=None,outline=None,width=3):d.ellipse(bb,fill=fill,outline=outline,width=width)
 def rect(bb,fill=None,outline=None,width=3):d.rectangle(bb,fill=fill,outline=outline,width=width)
 def poly(pts,fill=mid):d.polygon(pts,fill=fill)
 if kind=='sound':
  ell((271,111,459,299),fill=paper);ell((285,125,445,285),fill=bg)
  for rad in [69,58,43]:ell((x-rad,y-rad,x+rad,y+rad),outline=mid,width=2)
  ell((333,174,397,238),fill=gold);ell((359,200,371,212),fill=bg)
  for i in range(15):
   h=r.randint(8,65);rect((53+i*12,208-h,59+i*12,208+h),fill=mid)
   h=r.randint(8,65);rect((501+i*12,208-h,507+i*12,208+h),fill=gold)
 elif kind=='cinema':
  # An original film frame motif; story terms shape the internal arrangement without imitating posters.
  rect((105,116,625,296),fill=paper);rect((130,141,600,271),fill=bg)
  for a in range(114,610,38):rect((a,123,a+16,133),fill=bg);rect((a,279,a+16,289),fill=bg)
  for k in range(5):
   cx=175+k*92; h=r.randrange(20,92);poly([(cx-40,252),(cx,252-h),(cx+40,252)],mid if k%2 else gold)
  ell((339,156,388,205),fill=gold)
 elif kind in ('mountain','coast','water','nature','city','architecture','house'):
  ell((470,108,544,182),fill=gold)
  if kind=='mountain':
   for xx in range(54,670,118):
    h=r.randrange(55,151);poly([(xx-35,300),(xx+45,300-h),(xx+125,300)],mid);poly([(xx+23,300-h+42),(xx+45,300-h),(xx+68,300-h+42)],paper)
  elif kind in ('water','coast'):
   poly([(37,229),(193,185),(300,220),(463,193),(681,234),(681,319),(37,319)],mid)
   for a in range(233,321,17):line([(44+k*13,a+int(8*math.sin((k+r.random())*.4))) for k in range(49)],gold if a%2 else paper,2)
   if kind=='coast':poly([(48,305),(235,245),(385,305),(385,320),(48,320)],gold)
  elif kind=='nature':
   for xx in range(70,675,50):
    h=r.randint(50,150);line([(xx,307),(xx,307-h)],paper,4)
    for a in range(3):poly([(xx-35+a*8,280-a*26),(xx,307-h+a*13),(xx+35-a*8,280-a*26)],mid if a%2 else gold)
  elif kind in ('house','architecture'):
   poly([(140,196),(365,90),(590,196)],gold);rect((171,192,559,307),fill=mid)
   for xx in range(197,530,63):rect((xx,208,xx+33,307),fill=bg);line([(xx+16,214),(xx+16,292)],paper,3)
   rect((144,306,586,316),fill=paper)
  else:
   for xx in range(58,667,50):
    h=r.randint(44,165);rect((xx,312-h,xx+44,312),fill=mid if xx%3 else gold)
    for yy in range(320-h,299,18):rect((xx+9,yy,xx+17,yy+7),fill=bg);rect((xx+26,yy,xx+34,yy+7),fill=bg)
 elif kind in ('nba','nba_modern','wnba','nfl','soccer','mlb','nhl','tennis','golf','f1','auto'):
  if kind in ('auto','f1'):
   line([(105,275),(181,195),(277,173),(422,173),(505,215),(600,235),(627,264),(600,281),(105,281),(105,275)],paper,8)
   poly([(181,195),(276,180),(401,180),(475,215),(190,215)],mid)
   for xx in (220,512):ell((xx-40,244,xx+40,324),fill=bg,outline=gold,width=8);ell((xx-17,267,xx+17,301),fill=paper)
   for j in range(4):line([(40,100+j*22),(235,100+j*22)],mid,3)
  else:
   # Athletic field geometry, not athlete likeness or team logos.
   rect((113,111,617,304),outline=mid,width=4);line([(365,112),(365,304)],mid,3);ell((310,156,420,266),outline=mid,width=3)
   if kind=='nfl':
    ell((279,155,451,261),fill=gold,outline=paper,width=4);line([(308,208),(423,208)],bg,5)
    for xx in range(330,416,18):line([(xx,195),(xx,220)],bg,3)
   elif kind in ('nba','nba_modern','wnba'):
    ell((281,122,449,290),fill=gold,outline=paper,width=3);line([(281,206),(449,206)],bg,4);line([(365,122),(365,290)],bg,4);d.arc((285,122,445,290),85,275,fill=bg,width=5)
   elif kind in ('soccer','tennis','mlb','golf'):
    ell((284,125,446,287),fill=paper,outline=gold,width=4)
    if kind=='soccer':poly([(365,159),(410,190),(393,241),(337,241),(320,190)],bg)
    else:d.arc((286,131,435,281),30,210,fill=mid,width=7);d.arc((295,131,444,281),210,390,fill=gold,width=7)
   else:ell((282,171,448,247),fill=gold);rect((282,202,448,247),fill=mid);ell((282,171,448,223),fill=paper)
 elif kind in ('pizza','burger','drink','bowl','plate'):
  ell((243,89,487,330),fill=paper);ell((262,109,468,310),outline=mid,width=4)
  if kind=='pizza':
   ell((286,132,444,290),fill=gold,outline=bg,width=5)
   for i in range(14):
    a=r.random()*6.283;rad=r.randrange(10,63);xx=365+rad*math.cos(a);yy=211+rad*math.sin(a);ell((xx-9,yy-9,xx+9,yy+9),fill=mid)
  elif kind=='burger':
   d.pieslice((278,119,452,255),180,360,fill=gold);rect((278,195,452,217),fill=mid);rect((280,220,450,241),fill=bg);d.pieslice((280,207,450,281),0,180,fill=gold)
  elif kind=='drink':
   poly([(314,145),(416,145),(401,277),(329,277)],mid);line([(365,177),(388,112),(416,112)],gold,6);ell((320,140,410,155),fill=gold)
  elif kind=='bowl':
   d.pieslice((280,147,450,288),0,180,fill=mid)
   for j in range(6):d.arc((300+j*7,150+j*5,430-j*7,235-j*2),190,350,fill=gold,width=6)
  else:
   for j in range(9):
    xx=r.randrange(306,423);yy=r.randrange(155,270);ell((xx-18,yy-15,xx+18,yy+15),fill=mid if j%2 else gold)
 elif kind in ('desk','game'):
  rect((100,115,620,259),fill=mid);rect((113,128,607,246),fill=bg)
  for j in range(8):
   xx=r.randrange(131,590); yy=r.randrange(143,228);rect((xx,yy,xx+r.randint(10,25),yy+13),fill=gold if j%2 else paper)
  rect((343,260,387,294),fill=paper);rect((208,294,521,306),fill=paper)
  if kind=='desk':rect((74,316,656,325),fill=gold)
 elif kind=='fossil':
  # Fossil strata and skeletal geometry, not a copyrighted creature depiction.
  for j in range(6):line([(45+i*45,113+j*38+r.randint(-10,10)) for i in range(15)],mid,4)
  line([(175,246),(237,206),(292,174),(346,165),(404,173),(470,205),(533,243)],paper,9)
  for i in range(7):
   xx=226+i*40;line([(xx,194),(xx-12,235),(xx+8,270)],gold,5)
  ell((471,156,540,204),fill=paper);ell((512,166,523,177),fill=bg)
 elif kind=='banner':
  # Abstract textile card, clearly not a purported official national flag.
  poly([(208,109),(509,109),(509,266),(360,311),(208,266)],mid)
  for i in range(4):poly([(208+i*75,109),(252+i*75,109),(252+i*75,282),(208+i*75,269)],gold if i%2 else paper)
  line([(198,105),(198,315)],paper,6)
 elif kind=='market':
  rect((222,113,508,302),fill=paper);rect((244,137,486,278),fill=bg)
  for j in range(6):
   xx=270+j*36;h=r.randint(15,110);rect((xx,255-h,xx+20,255),fill=gold if j%2 else mid)
 else:
  # Abstract themed energy illustrations, deliberately no character faces, costumes or trademarks.
  if kind=='time':
   ell((273,114,457,298),fill=paper,outline=gold,width=5);ell((291,132,439,280),fill=bg)
   for a in range(12):
    t=a*math.pi/6;line([(365+62*math.sin(t),206+62*math.cos(t)),(365+72*math.sin(t),206+72*math.cos(t))],gold,3)
   line([(365,206),(365+r.randint(-45,45),155),(365,206),(410,228)],paper,6)
  elif kind=='shield':
   poly([(365,109),(466,155),(451,244),(365,309),(279,244),(264,155)],gold);poly([(365,134),(441,168),(427,231),(365,280),(303,231),(289,168)],bg)
  elif kind=='storm':
   poly([(390,88),(267,220),(350,220),(322,325),(465,178),(384,178)],gold);line([(390,88),(267,220),(350,220)],paper,5)
  elif kind=='fire':
   for j in range(4):
    x=295+j*43;poly([(x,301),(x-42,232),(x+3,120+r.randrange(60)),(x+38,233),(x+30,301)],gold if j%2 else mid)
  elif kind in ('cosmos','mystic'):
   for j in range(4):
    rad=35+j*20;ell((365-rad,206-rad,365+rad,206+rad),outline=gold if j%2 else mid,width=4)
   for j in range(7):
    t=j*2*math.pi/7+seed%10;xx=365+95*math.cos(t);yy=206+95*math.sin(t);ell((xx-8,yy-8,xx+8,yy+8),fill=paper)
   ell((343,184,387,228),fill=gold)
  else:
   n=5+seed%5
   for j in range(n):
    t=2*math.pi*j/n+r.random()*.12;u=t+.31;rad=r.randint(79,135)
    poly([(365,206),(365+rad*math.cos(t),206+rad*math.sin(t)),(365+rad*.82*math.cos(u),206+rad*.82*math.sin(u))],mid if j%2 else gold)
   ell((326,167,404,245),fill=paper);ell((343,184,387,228),fill=bg)
 # Item-specific title and metadata placed in a real printed caption area.
 rect((28,340,692,451),fill=paper)
 title=name.split(' — ')[0] if cat.startswith('music') else name
 subtitle=name.split(' — ',1)[1] if cat.startswith('music') and ' — ' in name else desc.split(' · ')[0].split('.')[0]
 size=38
 while size>20 and d.textlength(title,font=F(size))>635:size-=1
 if d.textlength(title,font=F(size))>635:
  title=title[:max(6,int(len(title)*630/d.textlength(title,font=F(size)))-1)]+'…'
 d.text((43,351),title,font=F(size),fill=bg)
 sub=subtitle[:90]
 while len(sub)>3 and d.textlength(sub,font=M(15))>635:sub=sub[:-2]+'…'
 d.text((43,414),sub,font=M(15),fill=bg)
 im.save(path,'WEBP',quality=83,method=3)
def main():
 inventory={}; created=0
 for key,row in ROWS.items():
  rid=hashlib.sha256(key.encode()).hexdigest()[:20]
  if key in licensed:
   v=licensed[key];filename=v['asset'];entry={**row,**v,'status':'verified-third-party'}
  elif key in concepts:
   v=concepts[key];filename=v['asset'];entry={**row,**v,'status':'original'}
  else:
   filename=rid+'.webp'
   if not (OUT/filename).exists():generate(row,OUT/filename);created+=1
   entry={**row,'asset':filename,'creator':'DraftRoom / original programmatic artwork','license':'Original artwork; no third-party source assets','source':'tools/build-original-art.py','evidence':'Generated entirely from drawing primitives, catalog title/description and a deterministic item seed. Font artwork: SIL OFL fonts, licenses in tools/art-fonts. No claim of exclusive copyright in machine-generated material.','status':'original'}
  f=OUT/filename
  entry['sha256']=hashlib.sha256(f.read_bytes()).hexdigest();inventory[key]=entry
 (ROOT/'docs/artwork-index.js').write_text('window.DraftArtwork='+json.dumps({k:v['asset'] for k,v in inventory.items()},ensure_ascii=False,separators=(',',':'))+';\n')
 (ROOT/'docs/artwork-licenses.json').write_text(json.dumps(inventory,ensure_ascii=False,separators=(',',':'))+'\n')
 # Remove superseded local files, never resurrect retired source images.
 used={v['asset'] for v in inventory.values()}
 for p in OUT.iterdir():
  if p.suffix in ('.webp','.svg') and p.name not in used:p.unlink()
 print('Artwork entries:',len(inventory),'new originals:',created,'licensed:',sum(v['status']=='verified-third-party' for v in inventory.values()))
if __name__=='__main__':main()
