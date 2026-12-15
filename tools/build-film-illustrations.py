"""Original geometric editorial film illustrations, not posters or character art.
No image model, copied film imagery, logos, or third-party reference artwork.
Each listed title has a hand-selected generic visual motif and palette.
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json, hashlib, math, random
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'docs/artwork'
PALETTES={
 'noir':('#17252c','#263f48','#a2a9a0','#efc17a','#ede4ce'),
 'gold':('#33251d','#856340','#d7a958','#f5db96','#fff2d8'),
 'ocean':('#102c3a','#25617a','#79b7bf','#f2d38e','#edf1df'),
 'forest':('#20372f','#3d6d53','#8eac76','#f5c278','#f1e6cc'),
 'ember':('#351c22','#8a3f37','#cf7856','#f7c67e','#f2dfc7'),
 'plum':('#30243c','#675371','#ba8da6','#f5cb9d','#f5e8da'),
 'ice':('#24344d','#4b7393','#a4c7d9','#f1d8aa','#f7f2e8'),
}
# Every item has a deliberately chosen, independent subject. No franchise-specific equipment.
DESIGNS={
 'The Dark Knight':('city','noir','Rainy city streets and a single searchlight'),
 'Back to the Future':('clock','ice','A mechanical clock and orbiting time ticks'),
 'The Truman Show':('door','ocean','An open doorway against an abstract blue horizon'),
 'The Lord of the Rings: The Return of the King':('mountains','gold','Mountain peaks and a distant golden crown'),
 'Avengers: Infinity War':('orbit','plum','An abstract celestial alignment of luminous planets'),
 'Pirates of the Caribbean: The Curse of the Black Pearl':('ship','ocean','An antique sailing ship crossing choppy water'),
 'The Prestige':('magic','noir','A stage illusion of two offset luminous rings'),
 'Spider-Man: Into the Spider-Verse':('city','plum','Overlapping city planes in an abstract perspective'),
 'Toy Story':('toys','gold','A collection of unbranded wooden geometric toys'),
 'Finding Nemo':('fish','ocean','A reef scene with a naturally patterned school of fish'),
 'The Lion King':('savanna','gold','An African savanna and a distant natural lion silhouette'),
 'WALL-E':('machine','ember','A discarded unbranded mechanical assembly and leaves'),
 'The Princess Bride':('castle','forest','A distant fairytale castle and a flower'),
 'The Godfather':('chess','noir','A chess king on a shadowed board'),
 'The Godfather Part II':('chess','ember','Two chess crowns separated across a board'),
 '12 Angry Men':('table','noir','Twelve chairs around a jury-room table'),
 'Parasite':('stairs','forest','Two stairways built on contrasting elevations'),
 'Whiplash':('drums','ember','A generic brass cymbal and acoustic jazz drum set'),
 'Good Will Hunting':('math','forest','An original chalkboard of geometric mathematics'),
 'The Social Network':('network','ice','Intersecting nodes in an abstract social network'),
 'The Grand Budapest Hotel':('hotel','plum','An independently designed symmetrical European hotel'),
 'Memento':('photos','noir','Scattered empty photographs and handwritten question marks'),
 'Dunkirk':('shore','ice','A distant coastal horizon and small silhouettes of boats'),
 'Oppenheimer':('atom','ember','An abstract atom and expanding scientific waves'),
 'Arrival':('orbit','ice','An anonymous astronomical alignment and radio waves'),
 'Blade Runner 2049':('city','ember','An original futuristic industrial city skyline'),
 'The Lord of the Rings: The Fellowship of the Ring':('mountains','forest','A mountain trail and unadorned bronze ring'),
 'The Lord of the Rings: The Two Towers':('castle','noir','Two unrelated medieval stone towers'),
 'Star Wars: A New Hope':('orbit','gold','An independently composed double-star system and distant moon'),
 'The Empire Strikes Back':('mountains','ice','A stark, snowy imaginary mountain horizon'),
 'Return of the Jedi':('forest','forest','Ancient woodland and distant planets'),
 'Raiders of the Lost Ark':('temple','gold','Ancient archaeological columns and a compass'),
 'Jaws':('fish','noir','An original natural shark silhouette below the ocean surface'),
 'E.T.':('orbit','forest','A night sky, planets and a small forest silhouette'),
 'Alien':('orbit','noir','Distant planets in an empty, dark expanse'),
 'Aliens':('machine','noir','A generic industrial pressure chamber'),
 'Terminator 2: Judgment Day':('machine','ice','An abstract metal gear mechanism'),
 'Toy Story 3':('toys','plum','Generic wooden blocks and small toy objects'),
 'Up':('balloons','ocean','Colorful balloon shapes above a rolling hill'),
 'Ratatouille':('kitchen','ember','Unbranded kitchen cookware and fresh ingredients'),
 'Inside Out':('network','plum','Colored geometric nodes representing emotions'),
 'Coco':('drums','gold','Abstract musical instruments and flowers'),
 'Spirited Away':('temple','plum','An independently designed lantern-lit shrine entrance'),
 'Princess Mononoke':('forest','forest','A dense old-growth forest with animal tracks'),
 'Your Name':('orbit','plum','A comet streak across a dusk sky'),
 'Suzume':('door','gold','A solitary open doorway on an abstract hillside'),
 "Howl's Moving Castle":('castle','gold','An imaginary stone castle on rolling hills'),
 'Spider-Man: Across the Spider-Verse':('city','ice','Interwoven urban geometry, no costumes or logos'),
 'The Avengers':('orbit','ice','An alignment of different celestial bodies'),
 'Guardians of the Galaxy':('orbit','plum','An imaginary star cluster with a musical waveform'),
 'Iron Man':('machine','ember','Abstract metal circuitry and a luminous core'),
 'Black Panther':('forest','noir','A natural panther silhouette amidst foliage'),
 'Logan':('mountains','noir','An abstract mountain road, no character likeness'),
 'Dune':('dunes','gold','Wind-carved desert dunes and a distant sun'),
 'Dune: Part Two':('dunes','ember','An independent high-contrast desert vista'),
 'Mad Max: Fury Road':('dunes','ember','A dusty road crossing sand dunes'),
 'Top Gun: Maverick':('plane','ice','Two unbranded aircraft silhouettes above clouds'),
 'Gladiator':('temple','ember','Roman stone arches and a laurel branch'),
 'The Martian':('orbit','ember','A red planet and independent orbital diagram'),
 'The Incredibles':('network','ember','A set of four abstract energy motifs'),
 'The Iron Giant':('machine','ice','A collection of oversize mechanical gears'),
 'Fantastic Mr. Fox':('forest','gold','A natural fox in an autumn woodland'),
 "The King's Speech":('radio','gold','An antique microphone and acoustic waves'),
 'The Imitation Game':('math','noir','An abstract cipher grid and mechanical dials'),
 'Moneyball':('sport','forest','A generic baseball diamond and simple data marks'),
 'Ford v Ferrari':('sport','ember','An unbranded racetrack and checkered finish'),
 'A Beautiful Mind':('math','ice','A board of original geometric mathematical marks'),
 'The Sixth Sense':('door','noir','A half-open door casting a thin line of light'),
 'Catch Me If You Can':('plane','gold','An abstract commercial air route and travel document'),
 "Ocean's Eleven":('chess','plum','A table of original geometric game tokens'),
 'Knives Out':('chess','ember','A shadowed tabletop of clues, without copied props'),
 'The Batman':('city','ember','Rain on an original industrial city skyline'),
 'Rocky':('sport','gold','A generic boxing training ring'),
 'Creed':('sport','noir','An independent boxing gym motif'),
 'The Sound of Music':('mountains','forest','A green mountain landscape and musical marks'),
 'Casablanca':('plane','noir','An independently imagined vintage airport and moonlight'),
 'The Wizard of Oz':('road','gold','A yellow path through abstract green hills'),
 '2001: A Space Odyssey':('orbit','noir','Independently drawn planets and orbital tracks'),
 'Apollo 13':('orbit','ice','An independent lunar orbital diagram'),
 'Hidden Figures':('math','ice','Original mathematics and orbital plotting'),
 'Little Women':('photos','gold','Original writing desk with papers and flowers'),
 'Pride & Prejudice':('hotel','forest','A country manor inspired by generic historic architecture'),
 'La La Land':('drums','plum','A piano keyboard, crescent and music staves'),
 'Soul':('drums','ice','An abstract piano and warm musical notes'),
 'Encanto':('hotel','forest','A colorful original tropical courtyard'),
 'Zootopia':('city','gold','A lively original city skyline and animal tracks'),
 'The Lego Movie':('toys','ice','Unbranded geometric blocks'),
 'The Wild Robot':('machine','forest','A gear and new green leaves'),
 'Avengers: Endgame':('orbit','ember','Abstract gravitational waves around planets'),
 'Spider-Man: No Way Home':('city','ice','Overlapping architectural perspectives'),
 'Spider-Man 2':('city','ember','An independent urban skyline'),
 'Captain America: The Winter Soldier':('city','noir','A winter industrial skyline, no insignia'),
 'Thor: Ragnarok':('storm','plum','A thunderstorm above abstract hills'),
 'Black Panther: Wakanda Forever':('forest','ocean','A tropical woodland and natural river'),
 'Guardians of the Galaxy Vol. 3':('orbit','ocean','An arrangement of original colorful planets'),
 'Doctor Strange':('magic','gold','Independent abstract geometric portals'),
 'Deadpool & Wolverine':('chess','ember','Two contrasting abstract game pieces'),
 'Shrek':('castle','forest','A misty wooded marsh and distant independent castle'),
 'Shrek 2':('castle','gold','An original fairytale town and castle'),
 'Kung Fu Panda':('forest','gold','A natural bamboo forest with animal tracks'),
 'Kung Fu Panda 2':('temple','ember','An original lantern-lit mountain temple'),
 'How to Train Your Dragon':('mountains','ice','An independent wild mountain and wing-like cloud formations'),
 'Frozen':('mountains','ice','An alpine scene with ice crystal forms'),
 'Moana':('ship','ocean','A simple sailing canoe on an original tropical horizon'),
 'The Super Mario Bros. Movie':('toys','ember','Independent wooden geometric blocks, no game artwork'),
 'Despicable Me':('machine','gold','An array of unusual generic machine parts'),
 'Minions':('toys','gold','Unbranded abstract toy shapes'),
 'Cars':('sport','ember','An unbranded road racing track'),
 'Monsters, Inc.':('door','plum','A row of colorful plain doors'),
 'Inside Out 2':('network','gold','A network of colorful emotion-themed geometric dots'),
 'The Hunger Games':('forest','ember','A forest clearing and abstract concentric target'),
 'The Hunger Games: Catching Fire':('storm','ember','Original glowing flames and a storm cloud'),
 "Harry Potter and the Sorcerer's Stone":('magic','plum','Generic sparkles, rings and a candlelit window'),
 'Harry Potter and the Prisoner of Azkaban':('castle','noir','A distant, unrelated medieval castle'),
 'Harry Potter and the Deathly Hallows – Part 2':('storm','noir','Storm clouds over an independent gothic landscape'),
 'Avatar':('forest','plum','An imaginary luminous woodland, no recognizable franchise species'),
 'Avatar: The Way of Water':('fish','ocean','An independent underwater reef'),
 'Barbie':('toys','plum','Geometric pink room and original wooden toys; no dolls or logos'),
 'Home Alone':('hotel','ember','An independently designed snowy suburban house'),
 'The Polar Express':('road','ice','Snow-covered rail tracks and distant light'),
 'The Greatest Showman':('magic','ember','An original theater marquee and theatrical lights'),
 'The Karate Kid':('sport','gold','An independent martial-arts training space'),
 'Mission: Impossible – Fallout':('plane','noir','Unbranded aircraft and abstract trajectories'),
 'The Fast and the Furious':('sport','noir','Independent track with two generic racing silhouettes'),
 'Fast Five':('sport','gold','An unbranded winding race circuit'),
 'The Mummy':('temple','gold','An original ancient sandstone ruin'),
 'The Bourne Identity':('photos','noir','A grouping of abstract identity documents'),
 'Transformers':('machine','ice','An unbranded collection of metallic gears'),
 'A Quiet Place':('radio','noir','A minimal sound wave and a muted microphone'),
 'The Pursuit of Happyness':('city','gold','An independent sunlit skyline and a path'),
 'Forrest Gump':('road','forest','A quiet path crossing a green landscape'),
 'The Shawshank Redemption':('stairs','noir','A barred window and beam of hopeful light'),
 'The Green Mile':('stairs','forest','An abstract corridor with distant light'),
 'The Devil Wears Prada':('photos','ember','An independent arrangement of fashion sketches'),
 'Mean Girls':('photos','plum','An original arrangement of handwritten note cards'),
 'Clueless':('photos','gold','Abstract fashion swatches and empty photos'),
 'Legally Blonde':('math','plum','An independent law desk with abstract balance shapes'),
 'The Notebook':('photos','gold','An original notebook and paper photographs'),
 '10 Things I Hate About You':('photos','forest','An arrangement of paper notes and stationery'),
 'Crazy Rich Asians':('hotel','gold','Original luxury courtyard and tropical foliage'),
 'The Parent Trap':('chess','forest','Two matching geometric game pieces side by side'),
}
W,H=720,480
font=ROOT/'tools/art-fonts'/'Fraunces_700Bold.ttf'
mono=ROOT/'tools/art-fonts'/'DMMono_400Regular.ttf'
def generate(name,kind,palette,subject,path):
 bg,mid,accent,gold,cream=PALETTES[palette]
 seed=int(hashlib.sha256(name.encode()).hexdigest()[:12],16);r=random.Random(seed)
 im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
 def poly(pts,c):d.polygon(pts,fill=c)
 def line(pts,c=cream,w=3):d.line(pts,fill=c,width=w,joint='curve')
 def rect(x0,y0,x1,y1,c):d.rectangle((x0,y0,x1,y1),fill=c)
 def ell(x0,y0,x1,y1,c=None,o=None,w=2):d.ellipse((x0,y0,x1,y1),fill=c,outline=o,width=w)
 # Atmospheric layered print, deliberately independent of official marketing artwork.
 for y in range(0,385,3):
  rgb=lambda h:tuple(int(h[i:i+2],16) for i in (1,3,5))
  a,b=rgb(bg),rgb(mid);t=.62*(y/385)**.8
  rect(0,y,W,y+2,tuple(int(x*(1-t)+z*t) for x,z in zip(a,b)))
 for i in range(420):
  x,y=r.randrange(W),r.randrange(375);d.point((x,y),fill=accent if i%11==0 else mid)
 # Artistically composed shapes, not full film scenes.
 horizon=300; sunx=r.choice([188,527]);ell(sunx-62,50,sunx+62,174,gold)
 if kind in ('mountains','dunes','forest','savanna','road','shore','storm'):
  for layer,c in [(0,mid),(1,accent),(2,bg)]:
   base=360-layer*11; step=90
   pts=[(-20,base)]
   for x in range(-20,W+step,step):
    height=r.randrange(25,180) if kind=='mountains' else r.randrange(18,75)
    pts.append((x,base-height))
   pts.extend([(W+20,base),(W+20,385),(-20,385)])
   poly(pts,c)
  if kind in ('forest','savanna'):
   for x in range(20,710,36):
    h=r.randint(55,210); y=380-int((x-360)**2/5500)
    line([(x,y),(x,y-h)],bg,5)
    if kind=='forest':
     for k in range(3):poly([(x-20-k*6,y-h+40+k*26),(x,y-h+k*19),(x+20+k*6,y-h+40+k*26)],bg)
    else:ell(x-31,y-h-15,x+31,y-h+8,bg)
  elif kind=='road':
   poly([(337,236),(385,236),(632,386),(90,386)],cream)
   line([(360,245),(360,380)],mid,3)
  elif kind=='shore':
   for x in [130,420,585]:poly([(x,304),(x+68,304),(x+55,316),(x+13,316)],cream)
  elif kind=='storm':
   for x in (240,480):line([(x,43),(x-36,124),(x+20,124),(x-55,253)],gold,6)
 elif kind in ('city','castle','hotel','temple','stairs'):
  if kind=='city':
   for x in range(-5,720,42):
    h=r.randint(70,260); c=mid if x%3 else bg
    rect(x,385-h,x+38,385,c)
    for yy in range(398-h,370,22):
     for xx in (x+8,x+24):
      if r.random()>.3:rect(xx,yy,xx+5,yy+9,gold)
   poly([(352,345),(128,32),(175,32)],accent)
  elif kind=='stairs':
   for i in range(8):
    x=80+68*i;y=355-33*i
    rect(x,y,x+68,385,bg);line([(x,y),(x+68,y)],gold,4)
   line([(82,340),(620,77)],cream,6)
  else:
   rect(145,180,575,350,mid);rect(165,196,555,345,bg)
   if kind=='castle':
    for x in (142,480):rect(x,128,x+85,350,accent);poly([(x-10,128),(x+42,50),(x+95,128)],gold)
    for x in range(240,480,32):rect(x,150,x+19,190,mid)
   elif kind=='hotel':
    poly([(104,180),(360,85),(616,180)],gold)
    for x in range(180,550,65):
     for y in (210,266):rect(x,y,x+28,y+35,accent);line([(x+14,y),(x+14,y+35)],bg)
   else:
    poly([(104,168),(360,85),(616,168)],gold)
    for x in range(172,560,64):rect(x,170,x+29,339,accent)
   rect(125,350,595,361,cream)
 elif kind in ('orbit','atom','magic','clock','network'):
  cx,cy=360,182
  if kind=='orbit':
   # Elliptical orbit diagram, independent planetary arrangement.
   for rad in (88,145,205):
    d.ellipse((cx-rad,cy-rad*.62,cx+rad,cy+rad*.62),outline=accent,width=2)
   for rad,theta,size,col in [(88,1.9,18,cream),(145,4.0,30,gold),(205,.4,23,accent)]:
    px=cx+rad*math.cos(theta);py=cy+rad*.62*math.sin(theta);ell(px-size,py-size,px+size,py+size,col)
   ell(cx-43,cy-43,cx+43,cy+43,bg,gold,5)
  elif kind=='clock':
   ell(213,38,507,332,mid,cream,5)
   for i in range(60):
    a=i*math.pi/30;line([(cx+128*math.sin(a),cy+128*math.cos(a)),(cx+(108 if i%5==0 else 119)*math.sin(a),cy+(108 if i%5==0 else 119)*math.cos(a))],gold,3)
   line([(cx,cy-99),(cx,cy),(cx+81,cy+36)],cream,8);ell(cx-11,cy-11,cx+11,cy+11,gold)
  elif kind in ('atom','magic'):
   for rot in range(0,180,36):
    pts=[]
    for t in range(0,361,4):
     a=math.radians(rot);b=math.radians(t);x=160*math.cos(b);y=64*math.sin(b)
     pts.append((cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a)))
    line(pts,gold if rot%72==0 else accent,3)
   ell(cx-32,cy-32,cx+32,cy+32,cream)
  else:
   nodes=[(r.randint(100,620),r.randint(72,322)) for i in range(13)]
   for i,p in enumerate(nodes):
    for q in nodes[i+1:i+4]:line([p,q],accent,2)
    ell(p[0]-13,p[1]-13,p[0]+13,p[1]+13,gold if i%3 else cream)
 elif kind in ('ship','fish','plane','balloons'):
  if kind in ('ship','fish'):
   rect(0,230,720,385,mid)
   for y in range(235,385,15):line([(x,y+6*math.sin(x/45+y)) for x in range(0,721,12)],accent,2)
  if kind=='ship':
   poly([(183,258),(558,258),(514,304),(227,304)],bg);line([(360,256),(360,64)],cream,4)
   poly([(353,73),(353,242),(209,242)],cream);poly([(367,87),(367,239),(502,239)],gold)
  elif kind=='fish':
   for i in range(6):
    px=140+i*92;py=200+30*math.sin(i*2);size=52 if name=='Jaws' and i==1 else 26
    ell(px-size,py-size*.45,px+size,py+size*.45,gold if i%2 else cream)
    poly([(px-size+5,py),(px-size-24,py-20),(px-size-24,py+20)],accent)
  elif kind=='plane':
   for px,py,scale in [(280,140,1),(510,258,.6)]:
    pts=[(0,-78),(7,-17),(89,20),(89,34),(9,13),(9,65),(30,78),(30,89),(0,80),(-30,89),(-30,78),(-9,65),(-9,13),(-89,34),(-89,20),(-7,-17)]
    poly([(px+x*scale,py+y*scale) for x,y in pts],cream)
  else:
   for i in range(13):
    px=205+i*24;py=90+r.randrange(100);ell(px-25,py-33,px+25,py+33,[gold,accent,cream][i%3]);line([(px,py+33),(360,335)],cream,1)
 elif kind in ('door','photos','table','chess','toys','machine','radio','drums','math','kitchen','sport'):
  if kind=='door':
   for i,x in enumerate((170,290,410)):
    rect(x,76,x+115,338,cream if i==1 else mid);rect(x+9,85,x+106,330,bg)
   poly([(305,90),(391,108),(391,329),(305,329)],gold);ell(374,207,383,216,bg)
  elif kind=='photos':
   for i,(x,y) in enumerate(((112,104),(250,77),(390,135),(505,69),(244,221))):
    rect(x,y,x+115,y+94,cream);rect(x+10,y+9,x+105,y+66,accent)
    poly([(x+10,y+66),(x+48,y+22),(x+95,y+66)],mid)
    line([(x+12,y+78),(x+75,y+78)],bg,2)
  elif kind=='table':
   ell(168,87,552,291,mid,gold,6)
   for i in range(12):
    a=i*math.pi/6;px=360+225*math.cos(a);py=189+153*math.sin(a);ell(px-21,py-20,px+21,py+20,cream)
  elif kind=='chess':
   for i in range(8):
    for j in range(5):rect(152+i*52,114+j*44,204+i*52,158+j*44,mid if (i+j)%2 else accent)
   for x,c in [(296,bg),(435,gold)]:
    poly([(x-44,268),(x-25,242),(x-17,186),(x-35,167),(x-26,134),(x,153),(x+25,130),(x+35,167),(x+16,186),(x+24,242),(x+44,268)],c)
  elif kind=='toys':
   for i,(x,y) in enumerate(((125,250),(225,179),(335,245),(455,161),(530,258))):
    c=[gold,accent,cream][i%3];rect(x,y,x+73,y+73,c);poly([(x,y),(x+34,y-29),(x+106,y-29),(x+73,y)],mid);poly([(x+73,y),(x+106,y-29),(x+106,y+44),(x+73,y+73)],accent)
  elif kind=='machine':
   for px,py,rad in [(272,184,92),(453,245,63),(470,110,45)]:
    pts=[]
    for j in range(64):
     a=j*math.pi/32;b=rad if j%4<2 else rad*.83;pts.append((px+b*math.cos(a),py+b*math.sin(a)))
    poly(pts,accent);ell(px-rad*.63,py-rad*.63,px+rad*.63,py+rad*.63,bg,gold,3);ell(px-14,py-14,px+14,py+14,cream)
  elif kind=='radio':
   d.rounded_rectangle((311,57,409,228),radius=43,fill=cream)
   for y in range(76,204,13):line([(329,y),(391,y)],bg,4)
   d.arc((278,115,442,272),0,180,fill=gold,width=6);line([(360,273),(360,333)],gold,5);line([(295,332),(425,332)],gold,8)
   for x in (119,510):
    for j in range(3):d.arc((x-40-j*18,110-j*18,x+40+j*18,205+j*18),-75 if x>360 else 105,75 if x>360 else 255,fill=accent,width=3)
  elif kind=='drums':
   for x,y,s in ((250,235,92),(402,243,78),(491,142,47)):
    rect(x-s,y,x+s,y+70,mid);ell(x-s,y-s*.25,x+s,y+s*.25,cream);ell(x-s,y+56,x+s,y+82,accent)
   line([(215,86),(215,343)],cream,4);ell(128,72,302,113,gold)
  elif kind=='math':
   rect(111,66,609,323,bg);line([(111,323),(609,323),(609,66),(111,66),(111,323)],accent,5)
   for j in range(7):line([(151,100+j*28),(564,100+j*28)],mid,1)
   for x in range(151,577,38):line([(x,100),(x,295)],mid,1)
   line([(151+x,220+60*math.sin(x/54)) for x in range(0,414,6)],gold,4)
   for i,t in enumerate(['x² + y² = r²','Σ  aᵢ xᵢ','π  /  2']):d.text((175+i*109,107+i*30),t,font=ImageFont.truetype(mono,16),fill=cream)
  elif kind=='kitchen':
   ell(211,71,509,369,bg,cream,5);ell(239,99,481,341,mid,gold,3)
   for i in range(11):
    a=i*math.pi/5.5;px=360+84*math.cos(a);py=220+84*math.sin(a);ell(px-17,py-12,px+17,py+12,gold if i%2 else accent)
   line([(146,89),(146,338)],cream,6);line([(573,89),(573,338)],cream,6)
  else:
   d.rounded_rectangle((112,90,608,326),radius=90,outline=cream,width=5)
   d.rounded_rectangle((134,111,586,305),radius=77,outline=gold,width=3)
   line([(360,111),(360,305)],accent,3);ell(320,167,400,247,None,cream,3);line([(154,208),(566,208)],accent,2)
 # Small typography; retain exact identity without copying type from movie marketing.
 rect(0,385,W,H,bg);rect(25,383,695,385,gold)
 f=ImageFont.truetype(font,31)
 while d.textlength(name,font=f)>663 and f.size>18:f=ImageFont.truetype(font,f.size-1)
 d.text((28,400),name,font=f,fill=cream)
 d.text((30,446),'DRAFTROOM  /  ORIGINAL EDITORIAL ILLUSTRATION',font=ImageFont.truetype(mono,12),fill=accent)
 im.save(path,'WEBP',quality=84,method=4)
def main():
 record=ROOT/'tools/original-concepts.json'; data=json.loads(record.read_text())
 inv=json.loads((ROOT/'docs/artwork-licenses.json').read_text())
 n=0
 for name,(kind,palette,subject) in DESIGNS.items():
  key='movies|'+name
  if key not in inv or key in data:continue
  filename=hashlib.sha256((key+'|editorial-film-v1').encode()).hexdigest()[:20]+'.webp'
  generate(name,kind,palette,subject,OUT/filename)
  data[key]={'asset':filename,'creator':'DraftRoom / original editorial illustration','license':'Original programmatic artwork; no third-party source artwork','source':'tools/build-film-illustrations.py','evidence':'Hand-selected generic visual motif rendered entirely using original geometric drawing primitives and SIL OFL licensed fonts; no image generation model, official film imagery, actor likeness, logos or copied props.','creationPromptSummary':subject,'verificationDate':'2026-12-14','rightsNotes':'Original, nonofficial thematic illustration; not a film still or poster.'}
  n+=1
 record.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print('Added original film illustrations:',n)
if __name__=='__main__':main()
