"""Original, locally rendered editorial artwork for fictional entertainment.
No copied characters, logos, screenshots, official props, external resources or
image-model calls. The hand-selected visual subjects are independent metaphors
for each item's theme, setting or abilities. All SVGs are static and self-contained.
"""
from pathlib import Path
import math, random, hashlib, json, html, re
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'docs/artwork'
W,H=720,480

# Palettes: deep background / midtone / luminous accent / warm high light.
PAL={
 'ember':('#1b1926','#692d38','#f47545','#ffd7a0'),
 'gold':('#192b2c','#645444','#e8b74e','#fff0b0'),
 'ice':('#101f32','#30516b','#70c5e5','#d3f3fd'),
 'ocean':('#101e32','#17516a','#43c7c4','#c9fff4'),
 'forest':('#132930','#235c4c','#7dc777','#ecedb5'),
 'violet':('#17192f','#543878','#ca91ff','#f3d6ff'),
 'ink':('#131b2c','#38445e','#899bb9','#f2f0df'),
 'rose':('#292037','#804565','#f3a0b6','#ffe9d6'),
 'storm':('#151d3b','#424e92','#a9b4ff','#f9e9be'),
 'copper':('#29232c','#754a3b','#e9a16c','#f7e2c7'),
 'acid':('#112b32','#336e69','#a8e76c','#f7ffd6'),
 'sand':('#28232f','#8a654f','#e6ba7c','#fff0d2'),
}
# Each map record contains a separate motif and palette chosen for the item.
# The symbols are generic natural phenomena, technology, and settings, never character art.
MAP={}
def add(category,rows):
 for row in rows.strip().splitlines():
  row=row.strip()
  if not row:continue
  name,kind,pal,subject=row.split('|',3)
  key=category+'|'+name
  if key in MAP:raise ValueError('Duplicate '+key)
  MAP[key]=(kind,pal,subject)

add('marvel',"""
Infinity Ultron|fracture|violet|Fracturing spacetime
Strange Supreme|ward|violet|Layered mystical protection
Dormammu|eclipse|ember|Otherworldly dimensional horizon
The Watcher|observatory|ice|Observing countless realities
Loki — God of Stories|branches|forest|Branching timelines
Thanos — six Stones|orbit|gold|Cosmic convergence
Dark Phoenix|flame|ember|Unbound psychic energy
Hela|thorn|forest|Otherworldly power
Magneto|magnet|copper|Metal in magnetic fields
Professor X|mind|ice|Interconnected thoughts
Cassandra Nova|mind|rose|Psychic distortion
Apocalypse|temple|violet|Ancient power architecture
Silver Surfer|comet|ice|A luminous cosmic trail
Ghost Rider|flame|ember|Supernatural fire
The Spot|portals|ink|Dimension-spanning apertures
Deadpool|repair|ember|Regenerating tissue, abstracted
Wolverine|metal|gold|Forged metal and resilience
Storm|lightning|storm|Weather manipulation
Captain Marvel|comet|gold|Stellar energy in motion
Ego|planet|rose|A living planetary landscape
Nightcrawler|portals|violet|Sudden dimensional passage
Spider-Man 2099|city|ice|Future-city traversal
Scarlet Witch|fracture|rose|Reality bending in crimson light
Thor|lightning|gold|Sky and thunder
Hulk|impact|forest|Overwhelming kinetic force
Iron Man|circuit|copper|High-energy engineering
Doctor Strange|ward|gold|Geometric spatial barriers
Vision|phase|gold|Matter becoming transparent
Shang-Chi|orbit|gold|Circular waves of energy
Spider-Man|web|ember|A natural web above city lights
Captain America|defense|ice|Resilient defense and leadership
Black Panther|forest|violet|Night forest and hidden energy
Ant-Man|scale|copper|Microscopic structures
Quicksilver|velocity|ice|High-speed motion
Mystique|phase|ocean|Changing physical form
Rogue|absorb|forest|Transferring energy
Gambit|charge|rose|Kinetic energy at play
Cyclops|beam|ember|Focused energy projection
Juggernaut|impact|copper|Unstoppable forward force
Cable|circuit|ice|Advanced circuitry and time
Venom|fluid|ink|A dark organic liquid
Carnage|fluid|ember|Unstable crimson fluid
Green Goblin|flight|forest|Experimental aerial technology
Doctor Octopus|machine|copper|Robotic engineering
Electro|lightning|ice|Electrical discharge
Sandman|dunes|sand|Wind-carved sand
Lizard|repair|forest|Regenerating organic forms
Miles Morales|web|violet|City web and electrical energy
Spider-Gwen|web|rose|Fine web geometry
Moon Knight|eclipse|ice|Moonlit city horizon
Agatha Harkness|absorb|violet|Absorbing mystical energy
Wong|portals|gold|Passages between spaces
Ancient One|mind|gold|Meditative dimensional clarity
Odin|temple|gold|Ancient celestial architecture
Gorr|thorn|ink|Deep shadows across stone
Daredevil|sound|ember|Acoustic echoes through a city
Kingpin|city|ink|A powerful urban presence
Blade|eclipse|ember|A nocturnal horizon
Fantastic Four — Mister Fantastic|string|ice|Elastic material under tension
Invisible Woman|defense|ocean|A translucent protective field
Human Torch|flame|gold|Rising fire and thermal currents
The Thing|crystal|sand|Rough stone forms
Doctor Doom|metal|forest|Metal and electrical force
Galactus|planet|violet|Planet-scale cosmic energy
Drax|impact|ink|Physical impact and endurance
Gamora|velocity|forest|Precision and swift movement
Groot|branches|forest|Rapid tree growth
Valkyrie|flight|ice|Highland sky and flight
Winter Soldier|metal|ink|Engineered metal and precision
Black Widow|tactics|ember|Interconnected tactical paths
Hawkeye|target|violet|Precision archery
Kate Bishop|target|rose|Precision and agile movement
Yelena Belova|tactics|sand|Infiltration routes
She-Hulk|impact|acid|Focused physical strength
Red Hulk|impact|ember|Heat and physical force
Namor|waves|ocean|Deep ocean currents
Red Skull|temple|ember|A shadowed historical stronghold
Star-Lord|observatory|copper|Space travel and exploration
Nebula|circuit|violet|Cyborg technology
Rocket Raccoon|machine|gold|Improvised machinery
War Machine|machine|ink|Heavy mechanical systems
Falcon|flight|gold|Airborne maneuvering
White Vision|phase|ice|Translucent geometries
Vulture|flight|forest|Mechanical flight
Mysterio|illusion|forest|Optical distortion
Shuri|circuit|violet|Inventive energy circuits
Killmonger|metal|gold|Tactical metalwork
Ultron|machine|ember|Robotic systems
Jane Foster — Mighty Thor|lightning|ice|A celestial thunderstorm
Ms. Marvel|crystal|violet|Luminous crystalline geometry
Mantis|mind|forest|Emotional resonance
Adam Warlock|comet|gold|Solar energy
Captain America — Mjolnir|defense|gold|Protection in a storm
Spider-Man — Tobey Maguire|web|copper|An organic web at dusk
Spider-Man — Andrew Garfield|web|ice|Urban web geometry at night
Thor — Ragnarok|lightning|storm|Thunder over distant hills
Hulk — Avengers|impact|forest|Unrestrained force
Iron Man — Hulkbuster|machine|copper|Heavy engineering
Thanos — no Stones|impact|violet|Titanic physical power
Loki — Avengers|illusion|forest|Trickery and shifting reflections
Jean Grey|mind|rose|Psychic resonance
Magneto — X-Men '97|magnet|violet|Suspended metal fields
Spider-Man — Iron Spider|circuit|ember|Mechanical web engineering
Wolverine — Deadpool & Wolverine|repair|gold|Material regeneration
Black Panther — Shuri|circuit|ice|Vibrational technology
Captain Marvel — Endgame|comet|ember|A brilliant cosmic trail
""")
add('anime',"""
Goku|beam|ice|Concentrated energy
Vegeta|beam|violet|Explosive energy projection
Beerus|eclipse|violet|Destructive cosmic energy
Broly|impact|acid|Escalating physical power
Gohan|lightning|ice|Intense explosive energy
Frieza|planet|ink|Cosmic force
Whis|clock|ice|Time and motion
Piccolo|repair|forest|Regeneration and focused energy
Naruto Uzumaki|velocity|gold|Swirling currents of energy
Sasuke Uchiha|portals|violet|Spatial displacement
Madara Uchiha|fracture|ember|Expansive spiritual energy
Itachi Uchiha|illusion|ember|Distorted perception
Kakashi Hatake|portals|storm|Dimensional movement
Hashirama Senju|branches|forest|Growing wood structures
Obito Uchiha|portals|ink|Passing between dimensions
Minato Namikaze|comet|gold|Instantaneous movement
Gaara|dunes|sand|Sand in motion
Pain|gravity|ember|Gravity and pressure
Monkey D. Luffy|string|ember|Elastic motion
Roronoa Zoro|metal|forest|Honed blade craftsmanship
Shanks|waves|copper|Ocean horizon and resolve
Kaido|stormcloud|violet|Mountain-sized storm energy
Whitebeard|fracture|ocean|Quaking ocean
Blackbeard|gravity|ink|Darkness and gravity
Sanji|flame|gold|Heat and motion
Trafalgar Law|grid|ocean|A bounded spatial field
Akainu|volcano|ember|Volcanic magma
Satoru Gojo|gravity|ice|An infinite spatial boundary
Ryomen Sukuna|fracture|ember|Space-cutting energy
Yuta Okkotsu|absorb|violet|Borrowed spiritual energy
Yuji Itadori|impact|ember|Close-range kinetic force
Megumi Fushiguro|thorn|ink|Shifting shadows
Toji Fushiguro|velocity|ink|Swift precision
Nobara Kugisaki|sound|rose|Resonant energy
Tanjiro Kamado|waves|ocean|Water and flow
Nezuko Kamado|flame|rose|Regenerative flame
Muzan Kibutsuji|repair|ember|Rapid regeneration
Yoriichi Tsugikuni|eclipse|gold|Radiant solar energy
Kyojuro Rengoku|flame|gold|Flames in motion
Tengen Uzui|sound|gold|Sound and rhythm
Akaza|impact|ice|Martial energy and force
Zenitsu Agatsuma|lightning|gold|Lightning speed
Inosuke Hashibira|forest|sand|Wild mountain terrain
Giyu Tomioka|waves|ink|Water currents
Gon Freecss|impact|forest|Concentrated physical force
Killua Zoldyck|lightning|ice|Electrical velocity
Meruem|crystal|forest|Adaptive precision
Isaac Netero|ward|gold|Rapid rhythmic energy
Hisoka|string|rose|Elastic deception
Kurapika|metal|gold|Interlinked chains, abstracted
Chrollo Lucilfer|mind|ink|Adaptive tactical knowledge
Edward Elric|machine|gold|Transmutation of matter
Alphonse Elric|metal|ice|Defensive metalwork
Roy Mustang|flame|ink|Controlled ignition
Scar|fracture|sand|Deconstructing matter
Father|gravity|gold|Absorption and distortion
King Bradley|target|ink|Extraordinary precision
Eren Yeager|scale|forest|Vast scale
Levi Ackerman|velocity|ice|Agile vertical movement
Mikasa Ackerman|velocity|ember|Fast aerial motion
Reiner Braun|defense|sand|Resilient surfaces
Armin Arlert|scale|gold|Colossal scale and planning
Saitama|impact|gold|Overwhelming kinetic force
Genos|circuit|gold|Cyborg energy output
Garou|fracture|storm|Adapting cosmic force
Tatsumaki|gravity|forest|Psychokinetic movement
Ichigo Kurosaki|beam|ember|A wave of spiritual energy
Sosuke Aizen|illusion|plum|Distorted senses
Kenpachi Zaraki|metal|ember|Intense spiritual pressure
Byakuya Kuchiki|petals|rose|Swirling petal-like forms
Sung Jinwoo|thorn|violet|A shadow realm
Cha Hae-In|comet|gold|Swift precision energy
Izuku Midoriya|lightning|forest|Surging strength
All Might|impact|ice|Heroic physical power
Katsuki Bakugo|impact|ember|Expanding explosive force
Shoto Todoroki|duality|ice|Heat and frost
Tomura Shigaraki|fracture|ink|Disintegrating matter
Shigeo Kageyama|mind|violet|Psychokinetic energy
Light Yagami|book|ink|A notebook and deduction
L Lawliet|tactics|ice|A deduction board
Denji|machine|ember|Mechanical rotation and motion
Makima|mind|rose|Interwoven control
Power|fluid|ember|Crimson fluid in motion
Lelouch Lamperouge|tactics|violet|Strategic command
""".replace('|plum|','|violet|'))
add('pokemon',"""
Mewtwo|mind|violet|Psychic energy
Mew|orbit|rose|Playful psychic orbit
Lugia|waves|ice|Deep sea and sky
Ho-Oh|comet|gold|Radiant flight
Rayquaza|stormcloud|forest|Upper-atmosphere currents
Groudon|volcano|ember|Rising land and magma
Kyogre|waves|ocean|Vast ocean currents
Dialga|clock|ice|Time and metallic geometry
Palkia|portals|rose|Spatial distortion
Giratina|fracture|ink|Inverted dimensions
Arceus|eclipse|gold|Celestial emergence
Darkrai|eclipse|violet|Night and dreams
Reshiram|flame|ice|Pale flame
Zekrom|lightning|ink|Dark thunderclouds
Kyurem|crystal|ice|Glacial ice
Xerneas|branches|ocean|Life and woodland
Yveltal|eclipse|ember|Twilight energy
Zygarde|grid|forest|Cellular structures
Solgaleo|eclipse|gold|Bright solar light
Lunala|eclipse|violet|Lunar light
Necrozma|crystal|ink|Refracted light
Zacian|metal|ice|Polished metal
Zamazenta|defense|ember|Protective energy
Eternatus|fracture|violet|Unstable cosmic space
Koraidon|volcano|copper|Ancient landscapes
Miraidon|circuit|violet|Future energy
Deoxys|orbit|ember|Extraterrestrial orbit
Celebi|branches|forest|Woodland and time
Jirachi|comet|gold|A wishing star
Victini|flame|gold|A radiant flame
Charizard|volcano|ember|Volcanic air currents
Blastoise|waves|ice|Powerful water pressure
Venusaur|petals|forest|Lush flowering vegetation
Pikachu|lightning|gold|Electrical sparks
Raichu|lightning|copper|Concentrated electrical energy
Eevee|forest|sand|Woodland pathways
Vaporeon|waves|ocean|Flowing water
Jolteon|lightning|gold|High-voltage electricity
Flareon|flame|ember|Warm glowing fire
Espeon|mind|rose|Psychic resonance
Umbreon|eclipse|ink|Moonlight in darkness
Leafeon|branches|forest|Growing leaves
Glaceon|crystal|ice|Glacial crystals
Sylveon|string|rose|Soft luminous ribbons
Gengar|thorn|violet|Mysterious shadows
Alakazam|mind|gold|Mental focus
Machamp|impact|copper|Physical power
Snorlax|hills|ocean|A quiet resting landscape
Dragonite|flight|gold|Sunny coastal skies
Tyranitar|crystal|forest|Rugged mineral formations
Salamence|flight|ember|Fast-moving highland clouds
Metagross|magnet|ice|Heavy magnetic metal
Garchomp|dunes|storm|Wind and rough terrain
Lucario|ward|ice|Luminous aura
Greninja|waves|ink|Swift flowing water
Infernape|flame|gold|Vigorous flame
Blaziken|flame|ember|Searing heat
Sceptile|forest|forest|Dense tropical foliage
Swampert|waves|sand|Flooded wetlands
Gardevoir|mind|forest|Protective psychic radiance
Gallade|metal|forest|Refined force and precision
Gyarados|stormcloud|ocean|Turbulent sea
Lapras|hills|ice|A serene icy coast
Aerodactyl|mountains|violet|Ancient rocky highlands
Scizor|metal|ember|Polished steel
Steelix|metal|ink|Underground metal strata
Onix|crystal|sand|Layered rock
Arcanine|flame|gold|Warm air and rapid motion
Ninetales|flame|sand|Pale golden light
Absol|eclipse|ice|An approaching storm
Flygon|dunes|forest|Dusty wind
Luxray|lightning|ice|Electric light
Electivire|circuit|gold|Heavy electrical discharge
Magmortar|volcano|ember|Volcanic heat
Krookodile|dunes|copper|Dry canyon terrain
Hydreigon|stormcloud|violet|Dark storm force
Volcarona|eclipse|gold|Sunlight and heat
Haxorus|crystal|gold|Angular mineral edges
Aegislash|metal|gold|Forged metal
Goodra|fluid|rose|Viscous rain
Decidueye|forest|forest|Quiet forest archery
Incineroar|flame|ember|Roaring flame
Primarina|waves|rose|Water and song
Mimikyu|thorn|sand|Hidden shadows
Dragapult|comet|ocean|A rapid spectral trail
Corviknight|flight|ink|Steel-colored mountain sky
Toxtricity|lightning|violet|Electrical resonance
Cinderace|impact|ember|Kinetic heat
Inteleon|waves|ice|Precision water energy
Rillaboom|sound|forest|Woodland rhythm
Meowscarada|petals|forest|Floral illusion
Skeledirge|volcano|ember|Fiery echoes
Quaquaval|waves|ocean|Water in rhythmic motion
Annihilape|impact|ink|Spectral kinetic force
Kingambit|metal|ember|Heavy forged metal
Tinkaton|machine|rose|Forged metallic structures
Ceruledge|flame|violet|Spectral heat
Armarouge|beam|gold|Focused thermal energy
Baxcalibur|crystal|ice|Glacial mountain edges
""")
add('games',"""
Minecraft|blocks|forest|Constructing a landscape from stone and wood
Mario Kart 8 Deluxe|track|ocean|Winding track with generic racing lanes
Tetris|blocks|ice|A stack of independent geometric blocks
The Legend of Zelda: Breath of the Wild|mountains|forest|An open mountain wilderness
Wii Sports|sport|ocean|A collection of ordinary sports courts
Super Smash Bros. Ultimate|impact|ember|A collision of abstract forces
Portal 2|portals|ice|Interconnected geometric doorways
Super Mario Odyssey|world|gold|Exploration across varied landscapes
Animal Crossing: New Horizons|island|ocean|A sunny island village
Stardew Valley|farm|gold|Growing fields and a country barn
Rocket League|sport|ember|A ball and a futuristic sports arena
Pokémon Gold and Silver|orbit|gold|Two different natural energy elements
The Sims 4|house|ocean|An independent suburban floor plan
Super Mario 64|castle|gold|An independent hilltop castle
Splatoon 3|paint|rose|Bright splashes of colored ink
Hollow Knight|cavern|violet|A deep underground cave
The Legend of Zelda: Ocarina of Time|forest|forest|Ancient woodland paths
The Legend of Zelda: Tears of the Kingdom|island|ice|Floating islands in the sky
Super Mario Galaxy|planet|violet|A whimsical planetary constellation
Super Mario Bros. 3|world|gold|Rolling hills and a winding path
Super Mario World|hills|forest|A bright green landscape
The Witcher 3: Wild Hunt|castle|copper|An ancient foggy fortress
Red Dead Redemption 2|dunes|copper|Open western frontier at dusk
Grand Theft Auto V|city|ocean|Coastal city roads and skyline
Grand Theft Auto: San Andreas|city|sand|Sunset over a palm-lined city
Portal|portals|gold|A geometric spatial passage
Half-Life 2|machine|ink|An abandoned industrial laboratory
BioShock|cavern|ocean|A shadowed underwater structure
The Elder Scrolls V: Skyrim|mountains|ice|Snowy peaks and a distant stone fortress
Fallout 3|city|sand|An empty weathered city skyline
Fallout 4|machine|copper|An abandoned workshop
Fallout: New Vegas|dunes|gold|A neon-lit desert horizon
The Last of Us|forest|forest|Nature reclaiming an empty city
The Last of Us Part II|hills|ink|Rain over a wooded coastline
God of War (2018)|mountains|ice|Ancient northern mountains
God of War Ragnarök|stormcloud|storm|Winter sky and storm
Uncharted 4|temple|gold|Overgrown ruins on an island
Horizon Zero Dawn|machine|forest|Ancient machinery amidst greenery
Horizon Forbidden West|island|ocean|A wild tropical coastline
Ghost of Tsushima|petals|gold|Wind across an autumn hillside
Marvel's Spider-Man|city|ember|An urban skyline and aerial routes
Marvel's Spider-Man 2|city|violet|An urban night landscape
Batman: Arkham City|city|ink|Dark and rain-soaked streets
Batman: Arkham Asylum|castle|ink|An isolated gothic compound
Elden Ring|temple|gold|Ancient ruins beneath a radiant sun
Dark Souls|castle|ink|A weathered stone fortress
Dark Souls III|flame|copper|Embers in a ruined courtyard
Bloodborne|city|violet|A gothic city beneath a moon
Sekiro: Shadows Die Twice|temple|ember|A distant hillside shrine
Celeste|mountains|rose|An alpine ascent
Hades|volcano|ember|An ancient subterranean realm
Terraria|cavern|forest|A landscape with hidden layers
Undertale|cavern|rose|A quiet, mysterious underground path
Subnautica|waves|ocean|An underwater canyon
No Man's Sky|planet|rose|Distant colored planets
Cuphead|magic|gold|Abstract vintage theatrical geometry
It Takes Two|strings|rose|Two independent paths intertwined
A Way Out|stairs|ink|An escape route through a corridor
Overcooked! 2|kitchen|ember|Busy cookware and fresh ingredients
Fortnite|island|violet|An island and gathering weather
Apex Legends|mountains|ember|Competing routes across rugged terrain
Overwatch|city|gold|Futuristic sunny city architecture
Team Fortress 2|machine|copper|An independent industrial arena
Counter-Strike 2|target|sand|Abstract precision and map geometry
Valorant|target|rose|Focused precision in a futuristic arena
League of Legends|forest|violet|A fantasy forest intersection
Dota 2|temple|ember|Ancient fantasy ruins and pathways
World of Warcraft|castle|forest|An expansive fantasy stronghold
Final Fantasy VII|machine|ice|An industrial energy city
Persona 5 Royal|city|ember|Abstract nocturnal city lights
Baldur's Gate 3|temple|violet|A fantasy ruin and branching roads
Civilization VI|world|gold|An evolving world of settlements
Pokémon Emerald|crystal|forest|An emerald mineral landscape
Pokémon HeartGold|eclipse|gold|A luminous golden horizon
Pokémon Platinum|metal|ice|Pale metallic crystal formations
Mario Kart Wii|track|gold|An ordinary scenic racing circuit
Donkey Kong Country|forest|forest|Deep tropical jungle
Metroid Prime|cavern|violet|An alien cavern environment
Sonic Mania|velocity|ice|A fast curving motion trail
Pac-Man|maze|gold|A geometric maze without game sprites
Street Fighter II|impact|copper|Martial-arts motion and energy
Tekken 8|impact|violet|Competing kinetic waves
Gran Turismo 7|track|ink|A technical racing circuit
Forza Horizon 5|track|gold|A scenic desert racing road
Monster Hunter: World|mountains|forest|A vast wild landscape
Hitman World of Assassination|tactics|ink|Interwoven urban routes
Roblox|blocks|copper|Open-ended geometric construction
Among Us|observatory|violet|An isolated space observatory
Call of Duty: Black Ops II|tactics|ink|A tactical route diagram
Call of Duty: Modern Warfare 2|city|sand|An abstract urban theater
Call of Duty: Warzone|world|ink|A terrain map and narrowing region
FIFA 23|sport|forest|An ordinary soccer pitch
EA Sports FC 24|sport|ocean|An ordinary soccer stadium
NBA 2K24|sport|copper|An indoor basketball court
Madden NFL 24|sport|forest|An American football field
Clash of Clans|castle|gold|A generic fortified village
Clash Royale|castle|violet|A pair of opposing fortifications
Brawl Stars|impact|gold|A colorful abstract arena
Pokémon GO|world|ocean|Exploration across a neighborhood map
Candy Crush Saga|blocks|rose|Bright geometric confectionery
Subway Surfers|track|copper|Parallel rail lines and urban motion
Temple Run|temple|forest|Ancient ruins and a winding path
Angry Birds|flight|ember|A flock of ordinary birds above hills
Geometry Dash|velocity|violet|Rhythmic geometric motion
Plants vs. Zombies|farm|forest|A garden and approaching night
Super Mario Bros. Wonder|petals|gold|A surreal flower-filled landscape
Super Mario Party|blocks|rose|Playful geometric party objects
Mario Kart DS|track|ice|An independent racing circuit
Super Smash Bros. Brawl|impact|gold|Competing forces in an arena
Super Smash Bros. Melee|impact|ice|A collision of kinetic waves
Pokémon Red and Blue|duality|ember|Warm and cool natural elements
Pokémon Sword and Shield|metal|gold|Forged metal craftsmanship
Pokémon Scarlet and Violet|duality|violet|Warm and violet energy
The Legend of Zelda: Majora's Mask|eclipse|violet|A looming moon over mountains
The Legend of Zelda: Twilight Princess|castle|ink|A coastal fortress at twilight
Cyberpunk 2077|city|rose|Neon urban architecture
Halo: Combat Evolved|orbit|ice|An orbital astronomical diagram
Halo 3|planet|gold|Distant planets and travel
Halo: Reach|comet|copper|A dusk horizon with space trails
Gears of War|machine|ink|Gears in industrial machinery
Resident Evil 4|forest|ink|Misty woodland village
Resident Evil Village|castle|ice|An isolated old village
Five Nights at Freddy's|machine|rose|A deserted mechanical workshop
The Walking Dead|city|ink|An empty urban horizon
Life Is Strange|clock|rose|Time and faded photographs
Detroit: Become Human|circuit|ice|Electronic circuitry and city lights
Uncharted 3|dunes|sand|A desert with distant ruins
Assassin's Creed II|city|gold|Historic Italian-inspired buildings
Assassin's Creed IV: Black Flag|ship|ocean|An independent sailing ship
Assassin's Creed Odyssey|temple|ocean|Ancient Mediterranean columns
Assassin's Creed Valhalla|ship|ice|A northern sailing vessel
The Forest|forest|ink|A dense misty forest
Rust|machine|copper|Weathered workshop materials
PUBG: Battlegrounds|world|sand|An abstract island map
Dead by Daylight|forest|violet|Dark woodland paths
Fall Guys|blocks|rose|A colorful geometric obstacle course
Genshin Impact|mountains|gold|Expansive mountain exploration
Honkai: Star Rail|orbit|violet|Cosmic travel lines
World of Tanks|machine|forest|Heavy mechanical engineering
Need for Speed: Most Wanted|track|gold|High-speed urban racing
Just Dance|sound|rose|Dance rhythm and colored light
Guitar Hero III|sound|ember|A musical waveform
Beat Saber|sound|ice|Rhythmic geometric motion
Astro Bot|planet|ocean|A playful outer-space landscape
Ratchet & Clank|machine|gold|Playful planetary engineering
""".replace('|strings|','|string|'))
class Card:
 def __init__(self,name,kind,palette,subject):
  self.name,self.kind,self.subject=name,kind,subject
  self.bg,self.mid,self.ac,self.hi=PAL[palette]
  self.seed=int(hashlib.sha256((name+'|'+kind).encode()).hexdigest()[:12],16)
  self.r=random.Random(self.seed);self.a=[]
 def emit(self,s):self.a.append(s)
 def path(self,d,fill='none',stroke='none',w=1,op=1):
  self.emit(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
 def circle(self,x,y,r,fill='none',stroke='none',w=1,op=1):
  self.emit(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{op}"/>')
 def ellipse(self,x,y,rx,ry,fill='none',stroke='none',w=1,op=1,rot=0):
  self.emit(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{op}" transform="rotate({rot} {x:.1f} {y:.1f})"/>')
 def rect(self,x,y,w,h,fill,stroke='none',sw=1,op=1,rx=0):
  self.emit(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"/>')
 def pts(self,pts):return ' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
 def poly(self,pts,fill,stroke='none',w=1,op=1):
  self.emit(f'<polygon points="{self.pts(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" opacity="{op}" stroke-linejoin="round"/>')
 def line(self,pts,stroke,w=1,op=1):
  self.emit(f'<polyline points="{self.pts(pts)}" fill="none" stroke="{stroke}" stroke-width="{w}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
 def glow(self,x,y,r):
  self.circle(x,y,r,'url(#glow)',op=.86)
 def stars(self,n=45):
  for _ in range(n):
   x,y=self.r.randint(12,708),self.r.randint(10,371);rad=self.r.choice([.55,.8,1.2,1.8,2.4]);self.circle(x,y,rad,self.hi,op=self.r.choice([.18,.36,.54,.76]))
 def ridge(self,y,height,col,step=55,op=1):
  pts=[(-15,390),(-15,y)]
  for x in range(-15,740,step):pts.append((x,y-self.r.randint(5,height)))
  pts.extend([(740,390)])
  self.poly(pts,col,op=op)
 def background(self):
  self.rect(0,0,720,480,'url(#bg)')
  self.glow(self.r.randint(230,490),152,self.r.randint(230,305))
  # Faint topographic lines create depth rather than a blank poster background.
  for i in range(6):
   y=49+i*58; self.path(f'M-50 {y} Q178 {y-80} 390 {y+10} T790 {y-20}',stroke=self.ac,w=.8,op=.12)
  self.stars(29)
 def bolt(self,x,y,length,angle=70):
  a=math.radians(angle);pts=[(x,y)]
  for i in range(1,11):
   t=length*i/10;v=self.r.uniform(-21,21)
   pts.append((x+math.cos(a)*t+math.sin(a)*v,y+math.sin(a)*t-math.cos(a)*v))
  self.line(pts,self.ac,13,.16);self.line(pts,self.ac,5,.75);self.line(pts,self.hi,1.6,.98)
 def rings(self,x,y,r,n=5,ellipse=1):
  for i in range(n):
   rad=r*(.23+.77*(i+1)/n);self.ellipse(x,y,rad,rad*ellipse,'none',self.ac if i%2 else self.hi,1+i*.36,.42+i*.075)
 def burst(self,x,y,n=23):
  for i in range(n):
   a=i*math.tau/n+self.r.uniform(-.09,.09);r=self.r.randint(35,70);R=self.r.randint(116,230)
   self.line([(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a)*R,y+math.sin(a)*R)],self.ac,1.3,.47)
 def mountain(self,snow=False):
  self.circle(491,110,52,self.hi,op=.85);self.ridge(280,132,self.mid,60,.95)
  for j in range(4):
   x=j*210-25; y=self.r.randint(130,225); l=x-115;r=x+170
   self.poly([(l,352),(x,y),(r,352)],self.bg,self.ac,1,.95)
   self.poly([(x,y),(x+48,y+76),(x+18,y+59),(x-18,y+93),(x-49,y+91)],self.hi if snow else self.ac,op=.65)
   self.poly([(x,y),(x+48,y+76),(x+170,352),(x+30,352)],self.mid,op=.9)
  self.ridge(365,47,self.bg,70)
 def forest(self):
  self.ridge(290,105,self.mid,52,.85)
  for layer in (0,1,2):
   for i in range(15):
    x=i*54-30+self.r.randrange(-10,11);y=300+layer*35;h=self.r.randint(30,105)+layer*23
    c=self.ac if layer==0 else self.mid if layer==1 else self.bg
    self.path(f'M{x} {y} L{x} {y-h}',stroke=c,w=2+layer*2,op=.9)
    for j in range(3):
     dy=j*h*.24;self.poly([(x,y-h+dy),(x-13-j*5,y-h+dy+45),(x+13+j*5,y-h+dy+45)],c,op=.88)
  self.path('M280 390 Q370 309 354 274 Q421 314 490 390Z',self.ac,op=.24)
 def city(self):
  self.circle(515,101,49,self.hi,op=.68)
  for layer in (0,1):
   for i in range(-1,13):
    x=i*62+layer*25;h=self.r.randrange(55,190)+layer*38;y=350-h;w=self.r.randrange(35,61)
    self.rect(x,y,w,390-y,self.mid if layer==0 else self.bg,self.ac,.65,.75+layer*.2)
    if layer==1:
     for row in range(y+10,335,19):
      for xx in range(x+5,x+w-3,12):
       if self.r.random()<.47:self.rect(xx,row,4,8,self.hi,op=.57)
   self.path('M-10 357 Q190 301 325 343 T740 285',stroke=self.ac,w=2,op=.5)
  self.path('M-60 400 Q300 325 440 350 T780 290',stroke=self.ac,w=11,op=.27)
  self.path('M-60 400 Q300 325 440 350 T780 290',stroke=self.hi,w=1.8,op=.85)
 def water(self):
  self.ridge(255,88,self.mid,75,.7)
  self.circle(522,107,42,self.hi,op=.78)
  for i in range(8):
   y=170+i*26;a=self.r.randint(18,62)
   self.path(f'M-60 {y} C80 {y-a} 180 {y+a} 310 {y-9} S570 {y-a} 790 {y+9} L790 395 L-60 395Z',self.mid if i%3==0 else self.bg if i%3==1 else self.ac,self.ac,1,.37+i*.06)
   self.path(f'M-60 {y} C80 {y-a} 180 {y+a} 310 {y-9} S570 {y-a} 790 {y+9}',stroke=self.hi,w=1.2,op=.5)
 def energy(self):
  k=self.kind;r=self.r
  x,y=r.randint(270,450),r.randint(145,210)
  self.glow(x,y,155)
  if k in ['orbit','planet','eclipse','observatory','comet','clock']:
   self.stars(54)
   if k=='planet':
    self.circle(x,y,95,'url(#sphere)',self.ac,1.4)
    for i in range(7):self.ellipse(x,y-30+i*10,88-i*2,13,'none',self.hi,1,.35,rot=-20)
   elif k=='eclipse':
    self.circle(x,y,108,'url(#glow)')
    self.circle(x,y,75,self.bg,self.ac,4)
    self.path(f'M{x-65} {y+38} Q{x} {y+137} {x+68} {y+30}',stroke=self.hi,w=4)
    self.burst(x,y,34)
   elif k=='comet':
    self.path(f'M-40 327 Q220 257 {x} {y}',stroke=self.ac,w=40,op=.19)
    for i in range(8):
     self.path(f'M{r.randrange(-180,50)} {r.randrange(280,410)} Q215 {r.randrange(160,290)} {x} {y}',stroke=self.hi if i%3==0 else self.ac,w=1.1+i*.38,op=.5)
    self.circle(x,y,43,'url(#sphere)');self.circle(x,y,16,self.hi)
   elif k=='clock':
    self.circle(x,y,112,self.bg,self.ac,2,.78)
    for i in range(60):
     a=i*math.tau/60;A=102 if i%5==0 else 108;self.line([(x+math.cos(a)*A,y+math.sin(a)*A),(x+math.cos(a)*113,y+math.sin(a)*113)],self.hi,2 if i%5==0 else .7,.85)
    self.line([(x-8,y-72),(x,y),(x+74,y+32)],self.hi,4);self.circle(x,y,6,self.ac)
   else:
    self.circle(x,y,59,'url(#sphere)',self.hi,1)
   if k not in ['comet','clock']:
    for i in range(4):
     a=95+i*32;self.ellipse(x,y,a,a*.41,'none',self.ac,1,.55,rot=(i*31+19))
     t=r.random()*math.tau;self.circle(x+a*math.cos(t),y+a*.43*math.sin(t),5+i*2,self.hi,op=.85)
  elif k in ['lightning','stormcloud','beam','velocity','impact','charge','absorb','gravity','fracture']:
   self.ridge(360,65,self.mid,90,.7)
   if k=='lightning' or k=='stormcloud':
    for i in range(8):
     cx=i*104+r.randrange(-20,20)
     self.ellipse(cx,75+r.randrange(-10,50),95,33,self.mid,op=.8)
    for i in range(3):self.bolt(175+i*172,r.randint(45,102),r.randint(190,285),r.randint(73,103))
   elif k=='beam' or k=='velocity' or k=='charge':
    y2=r.randint(62,133)
    for i in range(18):
     a=18+r.randrange(-10,11);self.path(f'M-40 {y+90+i*5} Q230 {y+50-i*4} 760 {y2+i*3}',stroke=self.ac if i%3 else self.hi,w=1+i*.4,op=.25+i*.025)
    self.circle(x,y,62,'url(#glow)');self.circle(x,y,9,self.hi)
   elif k=='fracture':
    self.burst(x,y,30)
    for i in range(17):
     a=i*math.tau/17;d=r.randint(35,140);cx=x+d*math.cos(a);cy=y+d*math.sin(a);s=r.randint(10,35)
     self.poly([(cx-s,cy+s),(cx+s*.3,cy-s*1.4),(cx+s,cy+s/2),(cx,cy+s*.6)],self.mid,self.hi,.85,.78)
    self.path(f'M{x-115} 18 L{x-26} {y-61} L{x-72} {y+19} L{x+20} {y+34} L{x-30} 385',stroke=self.hi,w=3)
   else:
    self.burst(x,y,31);self.rings(x,y,155,5,.69)
    self.circle(x,y,61,'url(#sphere)' if k=='gravity' else 'url(#glow)',self.ac,2)
    if k=='gravity' or k=='absorb':
     for i in range(10):
      a=i*math.tau/10;px=x+110*math.cos(a);py=y+77*math.sin(a);self.poly([(px-8,py+10),(px+4,py-12),(px+13,py+6)],self.ac,self.hi,.8)
    else:self.circle(x,y,18,self.hi)
  elif k in ['ward','portals','defense','phase','illusion','mind','sound','string','duality','repair','fluid','petals','web','branches','thorn']:
   if k in ['ward','defense','portals','phase','illusion','duality']:
    self.rings(x,y,145,4)
    for i in range(7):
     a=i*math.tau/7+r.random()*.2;px=x+115*math.cos(a);py=y+115*math.sin(a)
     self.circle(px,py,r.randint(5,14),self.ac,self.hi,1,.7)
    if k=='portals':
     self.ellipse(x-122,y,47,102,'url(#glow)',self.hi,2,.85,rot=20);self.ellipse(x+122,y,47,102,'url(#glow)',self.ac,3,.82,rot=-20)
    elif k=='defense':
     for j in range(5):self.path(f'M{x-140+j*14} 350 Q{x-175+j*15} {y} {x} {y-120+j*12} Q{x+175-j*15} {y} {x+140-j*14} 350',stroke=self.hi if j%2 else self.ac,w=2,op=.7)
    elif k=='duality':
     self.circle(x-62,y,72,'url(#sphere)',self.hi,1);self.circle(x+66,y,72,'url(#warm)',self.hi,1)
    elif k=='illusion' or k=='phase':
     for i in range(5):self.poly([(x-80+i*24,y-80),(x+38+i*21,y-54),(x+55+i*17,y+82),(x-65+i*12,y+65)],self.mid,self.hi,1,.22+i*.07)
    else:
     for j in range(3):
      n=5+j;self.poly([(x+85*math.cos(i*math.tau/n+j),y+85*math.sin(i*math.tau/n+j)) for i in range(n)],'none',self.hi,1.4,.75)
   elif k=='web':
    self.city()
    for i in range(13):
     a=i*math.tau/13;self.line([(x,y),(x+250*math.cos(a),y+250*math.sin(a))],self.hi,.8,.78)
    for j in range(1,7):
     R=j*35;self.poly([(x+R*math.cos(i*math.tau/13),y+R*math.sin(i*math.tau/13)) for i in range(13)],'none',self.hi,.8,.64)
   elif k=='branches' or k=='thorn':
    for i in range(11):
     a=r.uniform(-2.85,-.28);ex=x+r.randint(115,220)*math.cos(a);ey=345+r.randint(120,270)*math.sin(a);mx=(x+ex)/2;my=(345+ey)/2
     self.path(f'M{x} 391 Q{x-40} {my+55} {mx} {my} T{ex:.1f} {ey:.1f}',stroke=self.ac if i%3 else self.hi,w=2.8,op=.7)
     for j in range(3):
      dx=r.randrange(-45,46);dy=r.randrange(-38,22);self.path(f'M{mx:.1f} {my:.1f} Q{mx+dx:.1f} {my-8:.1f} {mx+dx*2:.1f} {my+dy*2:.1f}',stroke=self.hi,w=1,op=.58)
     if k=='branches':self.ellipse(ex,ey,13,5,self.ac,op=.7,rot=a*180/math.pi)
   elif k in ['mind','repair','petals']:
    coords=[(x+r.randint(-158,158),y+r.randint(-105,114)) for _ in range(20)]
    for i,(px,py) in enumerate(coords):
     for qx,qy in sorted(coords,key=lambda p:(p[0]-px)**2+(p[1]-py)**2)[1:4]:self.line([(px,py),(qx,qy)],self.ac,1,.39)
     if k=='petals':self.ellipse(px,py,r.randint(9,20),5,self.hi,op=.8,rot=r.randrange(180))
     else:self.circle(px,py,r.randint(3,8),self.ac,self.hi,.8,.7)
    self.circle(x,y,49,'url(#sphere)')
   else:
    for i in range(12):
     P=12+i*9;Y=y-60+i*13
     self.path(f'M-35 {Y} C140 {Y-P} 230 {Y+P} 354 {Y} S590 {Y-P} 760 {Y+P*.34}',stroke=self.ac if i%3 else self.hi,w=1+i*.42,op=.45+i*.025)
    if k=='fluid':
     for j in range(10):
      px=r.randint(100,620);py=r.randint(80,340);self.circle(px,py,r.randint(9,24),'url(#sphere)',self.ac,.6,.74)
  else:raise ValueError(k)
 def technical(self):
  k=self.kind;r=self.r
  if k in ['crystal','metal','magnet','scale','blocks']:
   self.ridge(354,70,self.mid,70,.8)
   for i in range(13):
    x=r.randint(95,625);y=r.randint(105,312);s=r.randint(18,54);h=r.randint(27,105)
    if k=='crystal':
     self.poly([(x-s,y),(x,y-h),(x+s,y),(x+s*.6,y+65),(x-s*.6,y+65)],self.mid,self.hi,1,.88)
     self.poly([(x,y-h),(x,y+65),(x+s*.6,y+65),(x+s,y)],self.ac,op=.66)
    elif k in ['metal','magnet']:
     self.poly([(x-s,y+8),(x+s,y-24),(x+s+18,y-1),(x-s+18,y+31)],self.ac,self.hi,1,.85)
     self.poly([(x-s,y+8),(x-s+18,y+31),(x+s+18,y-1),(x+s,y+13)],self.mid)
    else:
     self.poly([(x-s,y),(x,y-s*.6),(x+s,y),(x,y+s*.6)],self.hi,self.ac,.65,.86)
     self.poly([(x-s,y),(x,y+s*.6),(x,y+s*1.6),(x-s,y+s)],self.mid,self.ac,.65)
     self.poly([(x,y+s*.6),(x+s,y),(x+s,y+s),(x,y+s*1.6)],self.ac,self.hi,.65,.86)
   if k=='magnet':
    for i in range(6):self.ellipse(360,190,95+i*21,37+i*16,'none',self.hi,1,.54,rot=20)
  elif k in ['circuit','machine','grid','tactics','target','maze','book']:
   for i in range(14):
    x=r.randint(25,690);y=r.randint(25,350);a=r.randrange(35,130)
    self.path(f'M{x} {y} h{a} l24 -24 v-32',stroke=self.ac,w=1.25,op=.43);self.circle(x,y,3,self.hi,op=.72)
   if k=='machine':
    for cx,cy,R in [(253,177,78),(438,207,96),(499,97,39)]:
     pts=[]
     for j in range(72):
      a=j*math.tau/72;rad=R if j%4<2 else R*.82;pts.append((cx+rad*math.cos(a),cy+rad*math.sin(a)))
     self.poly(pts,self.mid,self.hi,1.5);self.circle(cx,cy,R*.65,self.bg,self.ac,2);self.circle(cx,cy,R*.20,self.ac,self.hi,1)
   elif k=='target':
    self.rings(360,185,130,6);self.line([(165,185),(555,185)],self.hi,1,.64);self.line([(360,17),(360,353)],self.hi,1,.64);self.circle(360,185,14,self.hi)
   elif k=='book':
    self.poly([(174,101),(352,121),(352,309),(174,286)],self.ac,self.hi,1,.84);self.poly([(368,121),(546,101),(546,286),(368,309)],self.mid,self.hi,1,.84)
    for i in range(8):
     self.line([(198,138+i*17),(327,153+i*17)],self.bg,2,.75);self.line([(392,153+i*17),(521,138+i*17)],self.hi,1.4,.75)
   elif k=='maze':
    for i in range(6):
     a=32+i*19;self.path(f'M{360-a} {180-a} h{a*2} v{a*2} h{-a*1.5}',stroke=self.ac,w=4,op=.8)
   else:
    for i in range(6):
     for j in range(4):
      x=150+i*69;y=54+j*70;self.rect(x,y,57,54,self.bg,self.ac,1,.7)
      if r.random()<.53:self.circle(x+28,y+27,10,self.ac,self.hi,.7,.7)
    self.path('M179 81 L317 151 L386 221 L524 291',stroke=self.hi,w=2.5,op=.9)
  else:raise ValueError(k)
 def scenery(self):
  k=self.kind;r=self.r
  if k in ['city']:self.city()
  elif k in ['mountains','hills','dunes','volcano','world','island','farm','track','sport','stairs']:
   if k=='mountains':self.mountain(True)
   elif k=='volcano':
    self.ridge(345,115,self.mid,75,.8);self.poly([(110,385),(290,119),(346,142),(391,104),(607,385)],self.bg,self.ac,1)
    for i in range(5):self.path(f'M{330+i*9} 139 Q{360+i*12} 190 {298+i*31} 246 T{270+i*40} 390',stroke=self.hi if i%2 else self.ac,w=3+i*1.3,op=.8)
    for i in range(9):self.circle(340+r.randrange(-100,115),r.randrange(20,139),r.randrange(3,11),self.ac,op=.45)
   elif k=='island':
    self.water();self.ellipse(370,270,180,58,self.mid,self.hi,1);self.poly([(206,267),(365,142),(529,267)],self.ac,self.hi,1,.86)
    for x in [305,407,455]:
     self.line([(x,246),(x-5,205)],self.bg,3);self.ellipse(x,197,29,11,self.bg,op=.9)
   elif k=='sport':
    self.rect(120,73,480,250,self.mid,self.hi,2,.75,7)
    self.rect(143,94,434,208,'none',self.hi,2,.9);self.line([(360,94),(360,302)],self.hi,2);self.circle(360,198,47,'none',self.hi,2)
    for x in (144,489):self.rect(x,142,88,113,'none',self.hi,1.5)
    self.circle(362,196,20,'url(#sphere)',self.hi,1)
   elif k=='track':
    self.ridge(291,94,self.mid,72,.7)
    self.path('M126 390 C-32 165 242 98 321 199 S711 252 590 97',stroke=self.bg,w=66)
    self.path('M126 390 C-32 165 242 98 321 199 S711 252 590 97',stroke=self.ac,w=62,op=.35)
    self.path('M126 390 C-32 165 242 98 321 199 S711 252 590 97',stroke=self.hi,w=2,op=.8)
   elif k=='stairs':
    for i in range(9):self.rect(70+i*70,344-i*29,72,46+i*29,self.mid,self.ac,1,.85)
    self.path('M75 341 L625 92',stroke=self.hi,w=2.6)
   elif k=='world':
    for i in range(7):
     x=r.randint(80,640);y=r.randint(90,290);self.ellipse(x,y,r.randrange(30,90),r.randrange(20,55),self.mid,self.ac,1.3,.86)
    self.path('M85 290 Q130 81 325 163 T639 104',stroke=self.hi,w=2,op=.85)
   else:
    self.circle(513,98,49,self.hi,op=.75)
    for i in range(3):
     y=260+i*49;self.path(f'M-40 {y} Q120 {y-100} 280 {y-40} T760 {y-62} L760 390 H-40Z',self.mid if i==0 else self.ac if i==1 else self.bg,op=.82)
    if k=='farm':
     self.poly([(259,205),(369,139),(477,205)],self.hi);self.rect(273,205,190,98,self.mid,self.hi,1.5)
     for i in range(6):self.line([(30+i*58,390),(245+i*23,304)],self.ac,2,.7)
   if k=='hills':self.path('M0 390 Q270 309 382 351 T720 290',stroke=self.hi,w=2,op=.3)
  elif k in ['forest','cavern']:
   if k=='forest':self.forest()
   else:
    self.glow(360,219,164)
    for i in range(10):
     x=i*82-15;self.poly([(x-50,0),(x+45,0),(x+r.randint(-20,36),r.randint(50,185))],self.bg,self.ac,.9)
     self.poly([(x-58,390),(x+52,390),(x+r.randint(-20,20),r.randint(245,361))],self.mid,self.ac,.9)
    self.path('M119 390 Q230 270 350 306 Q419 331 534 390',stroke=self.hi,w=2,op=.7)
  elif k in ['castle','temple','house']:
   self.ridge(331,100,self.mid,71,.75);self.circle(501,103,39,self.hi,op=.72)
   self.rect(151,167,418,171,self.bg,self.ac,1.4)
   if k=='castle':
    for x in [144,478]:
     self.rect(x,124,93,219,self.mid,self.ac,1);self.poly([(x-10,124),(x+47,60),(x+103,124)],self.ac,self.hi,1)
    for x in range(255,480,48):self.rect(x,202,18,38,self.hi,op=.63)
   elif k=='temple':
    self.poly([(102,164),(359,69),(618,164)],self.mid,self.hi,1.3)
    for x in range(185,530,64):self.rect(x,170,28,162,self.ac,self.hi,1,.85)
   else:
    self.poly([(112,169),(359,69),(608,169)],self.ac,self.hi,1);self.rect(196,195,70,67,self.mid,self.hi,1);self.rect(453,195,70,67,self.mid,self.hi,1)
   self.rect(123,341,474,9,self.ac);self.rect(104,350,516,14,self.mid)
  elif k in ['ship','flight','waves']:
   self.water()
   if k=='ship':
    self.poly([(182,264),(538,264),(489,308),(242,308)],self.bg,self.hi,1.7)
    self.line([(359,92),(359,264)],self.hi,3);self.poly([(350,88),(350,254),(222,254)],self.mid,self.hi,1.3);self.poly([(370,104),(370,249),(490,249)],self.ac,self.hi,1.3)
   if k=='flight':
    for i in range(7):
     x=125+i*77;y=100+r.randrange(0,80);self.path(f'M{x-16} {y+5} Q{x-5} {y-15} {x} {y+1} Q{x+13} {y-12} {x+21} {y+8}',stroke=self.hi,w=1.6,op=.85)
  elif k=='kitchen':
   self.circle(360,195,128,self.mid,self.hi,3);self.circle(360,195,104,self.bg,self.ac,1.5)
   for i in range(15):
    a=r.random()*math.tau;b=r.randrange(22,96);self.ellipse(360+b*math.cos(a),195+b*math.sin(a),r.randint(7,17),r.randint(4,11),self.hi if i%2 else self.ac,op=.8,rot=r.randrange(180))
  elif k=='paint':
   for i in range(20):
    x=r.randint(55,680);y=r.randint(55,339);rad=r.randint(12,46)
    self.circle(x,y,rad,self.ac if i%2 else self.hi,op=.4+r.random()*.32)
    self.path(f'M{x} {y} l{r.randrange(-49,49)} {r.randrange(-49,49)}',stroke=self.hi,w=1.5,op=.7)
  else:raise ValueError(k)
 def focal_subject(self,category):
  """Independent visual subjects, selected separately from colors and backgrounds."""
  n=self.name;k=self.kind
  a,b,c=self.bg,self.ac,self.hi
  if n in ('Hulk','Hulk — Avengers','She-Hulk','Red Hulk','Juggernaut','Saitama','All Might','Broly','Machamp'):
   # Huge split boulder, lifted debris and radiating cracks, no character body.
   self.poly([(167,323),(207,219),(294,153),(371,185),(436,124),(513,207),(560,313)],self.mid,c,1.6,.94)
   self.poly([(167,323),(294,153),(321,283),(263,323)],a,b,1.2)
   self.poly([(371,185),(436,124),(513,207),(453,259),(397,220)],b,c,1.2,.84)
   self.path('M371 185 L331 235 L390 259 L356 320 L425 370',stroke=c,w=4)
   for x,y,z in [(128,182,21),(565,162,27),(240,105,14),(460,75,19),(600,255,17)]:
    self.poly([(x-z,y+z),(x,y-z),(x+z,y+z*.45)],self.mid,c,1)
  elif n in ('Wolverine','Wolverine — Deadpool & Wolverine','Roronoa Zoro','Aegislash','Zacian','Kenpachi Zaraki','Gallade','Winter Soldier'):
   # Smithy: original unbranded bars and glowing forge, not a franchise weapon.
   self.path('M95 305 Q360 185 620 305 L620 360 H95Z',a,b,1.5)
   self.ellipse(360,269,143,31,'url(#glow)')
   for i in range(3):
    x=208+i*103
    self.poly([(x,279),(x+29,127),(x+42,119),(x+49,152),(x+19,296)],a,c,2)
    self.poly([(x+12,273),(x+36,139),(x+39,149),(x+21,286)],b)
   for i in range(16):
    x=195+self.r.randint(0,330);y=145+self.r.randint(0,135);self.circle(x,y,self.r.choice([1,2,3]),c,op=.72)
  elif n in ('Iron Man','War Machine','Iron Man — Hulkbuster','Cyborg','Genos','Miraidon','Electivire','Shuri','Black Panther — Shuri'):
   # Generically assembled fictional reactor test rig, not suit or chest emblem.
   self.rect(210,86,300,214,a,c,1.5,.92,18)
   self.rect(232,107,256,173,self.mid,b,1,.86,9)
   self.ellipse(360,193,75,58,'url(#sphere)',c,3)
   for i in range(8):
    t=i*math.tau/8;x=360+97*math.cos(t);y=193+74*math.sin(t)
    self.circle(x,y,8,a,c,1.5);self.line([(x,y),(360+70*math.cos(t),193+54*math.sin(t))],b,3)
   for x in (260,460):self.path(f'M{x} 300 v35 h{-60 if x<360 else 60}',stroke=c,w=3)
  elif n in ('Pikachu','Raichu','Jolteon','Killua Zoldyck','Zenitsu Agatsuma','Electro','Luxray'):
   # An electrical experiment with two anonymous metal terminals, not a creature design.
   for x in (242,480):
    self.rect(x-4,224,8,112,c,op=.82);self.ellipse(x,220,29,11,self.mid,c,1.5);self.rect(x-29,335,58,8,a,b,1)
   pts=[(242,213),(286,190),(319,220),(349,176),(386,210),(420,169),(480,213)]
   self.line(pts,b,17,.25);self.line(pts,c,3.6)
  elif n in ('Blastoise','Vaporeon','Gyarados','Kyogre','Greninja','Tanjiro Kamado','Giyu Tomioka','Subnautica'):
   # A cresting wave formed from curves and sea spray.
   self.path('M105 318 C162 244 256 333 294 210 C334 80 515 99 543 201 C509 149 454 164 443 212 C404 326 551 279 632 321 L632 370 H105Z',a,c,1.6,.88)
   self.path('M107 317 C186 238 262 337 298 212 C344 77 514 112 543 201 C502 152 459 172 445 212',stroke=c,w=6,op=.91)
   self.path('M171 329 Q281 267 307 217 Q386 83 499 156',stroke=b,w=3,op=.9)
   for i in range(18):
    x=self.r.randint(365,570);y=self.r.randint(100,190);self.circle(x,y,self.r.randrange(1,5),c,op=.51)
  elif n in ('Goku','Vegeta','Gohan','Naruto Uzumaki','Captain Marvel','Captain Marvel — Endgame','Adam Warlock','Ichigo Kurosaki','Ryomen Sukuna'):
   # Original whirl of energy, angles and density vary with each item.
   cx=325+self.r.randint(-50,50);cy=188
   for i in range(9):
    RR=27+i*12
    self.path(f'M{cx-RR} {cy+RR*.32} C{cx-RR} {cy-RR} {cx+RR} {cy-RR} {cx+RR} {cy} S{cx-RR*.55} {cy+RR} {cx-RR*.4} {cy-RR*.55}',stroke=c if i%3==0 else b,w=1.6+i*.43,op=.58+i*.035)
   self.circle(cx,cy,35,'url(#sphere)',c,1)
  elif n in ('Spider-Man','Miles Morales','Spider-Gwen','Spider-Man — Tobey Maguire','Spider-Man — Andrew Garfield','Spider-Man 2099','Spider-Man — Iron Spider'):
   # A natural dew-covered spiderweb stretched between independent skyscraper facades.
   cx=455;cy=141
   for i in range(10):
    t=i*math.tau/10;self.line([(cx,cy),(cx+230*math.cos(t),cy+230*math.sin(t))],c,1.1,.76)
   for j in range(1,7):
    RR=j*30;self.poly([(cx+RR*math.cos(i*math.tau/10),cy+RR*math.sin(i*math.tau/10)) for i in range(10)],'none',c,.9,.7)
   for j in range(8):
    t=self.r.random()*math.tau;RR=self.r.choice([60,90,120,150]);self.circle(cx+RR*math.cos(t),cy+RR*math.sin(t),2.7,c,op=.72)
  elif n in ('Charizard','Groudon','Akainu','Magmortar','Skeledirge','Hades','Infernape','Blaziken','Flareon','Arcanine','Human Torch','Ghost Rider','Kyojuro Rengoku','Roy Mustang'):
   # A split rock and molten, rising sparks, independent natural phenomenon.
   self.poly([(152,330),(234,250),(306,278),(357,215),(413,255),(488,231),(566,330)],a,c,1.4,.95)
   self.path('M357 215 L334 267 L399 288 L364 331',stroke=c,w=5.5)
   for i in range(5):
    x=232+i*56;self.path(f'M{x-37} 293 Q{x-61} 236 {x} {142+self.r.randint(-51,40)} Q{x-3} 214 {x+35} 222 Q{x+65} 277 {x+32} 293Z',b,c,.8,.5+i*.08)
  elif n in ('Light Yagami','L Lawliet','The Sims 4','Hitman World of Assassination','Among Us'):
   if n=='Light Yagami':
    # Plain notebook, a pen and desk lamplight; no replica inscription.
    self.poly([(198,107),(487,92),(544,295),(257,315)],self.mid,c,1.2)
    for i in range(7):self.line([(250+i*5,140+i*21),(478+i*4,127+i*21)],c,1.1,.64)
    self.line([(480,178),(554,294)],c,6);self.circle(555,295,2,a)
   elif n=='The Sims 4':
    self.rect(195,94,330,223,self.mid,c,2)
    self.rect(215,114,290,183,a,c,1.5);self.line([(360,114),(360,297)],c,2.5);self.line([(215,211),(360,211),(505,211)],c,2.5)
    for x,y in ((236,126),(386,126),(236,234),(386,234)):self.rect(x,y,81,45,b,c,1,.84,4)
   elif n=='Among Us':
    self.ellipse(360,182,153,93,a,c,1.7)
    self.ellipse(360,182,125,69,'url(#sphere)',b,1.3)
    for x in (222,498):self.path(f'M{x} 182 l{-56 if x<360 else 56} 44 v37',stroke=c,w=5)
    self.rect(246,270,228,54,self.mid,c,1.5)
   else:
    for i in range(5):
     x=165+i*89;y=90+(i%2)*91
     self.rect(x,y,74,67,self.mid,c,1.1,.9)
     self.line([(x+7,y+11),(x+53,y+11)],b,3)
    self.path('M201 135 L291 224 L376 132 L465 224 L551 134',stroke=c,w=2.3)
  elif n in ('Minecraft','Tetris','Roblox','Super Mario Party','Fall Guys','Candy Crush Saga'):
   # Independent three-dimensional geometric arrangement, not game textures or boards.
   for i,(x,y,h) in enumerate([(162,262,58),(248,222,77),(334,267,70),(420,170,96),(506,257,64)]):
    w=62
    self.poly([(x,y),(x+w,y-32),(x+2*w,y),(x+w,y+32)],c,b,1)
    self.poly([(x,y),(x+w,y+32),(x+w,y+32+h),(x,y+h)],self.mid,c,.8)
    self.poly([(x+w,y+32),(x+2*w,y),(x+2*w,y+h),(x+w,y+32+h)],b,c,.8)
  elif n in ('Mario Kart 8 Deluxe','Mario Kart Wii','Mario Kart DS','Gran Turismo 7','Forza Horizon 5','Need for Speed: Most Wanted','Rocket League'):
   # Three independent, abstract speed forms; no vehicle brand or game design.
   for x,y in [(201,245),(391,179),(506,304)]:
    self.poly([(x-51,y+13),(x-22,y-8),(x+33,y-11),(x+53,y+9),(x+37,y+22),(x-45,y+22)],b,c,1.1)
    for xx in (x-24,x+33):self.circle(xx,y+21,10,a,c,1)
  elif n in ('Red Dead Redemption 2','Grand Theft Auto: San Andreas','The Witcher 3: Wild Hunt','Elden Ring','Skyrim','The Elder Scrolls V: Skyrim','The Legend of Zelda: Breath of the Wild','Genshin Impact','Ghost of Tsushima','Uncharted 4'):
   self.ridge(365,60,a,47,.92)
   if n=='Red Dead Redemption 2':
    for x in (221,493):
     self.rect(x,205,12,107,a);self.path(f'M{x+6} 243 l-29 -18 v-25 M{x+6} 258 l33 -20 v-25',stroke=a,w=10)
    self.path('M0 374 Q170 300 360 338 T720 323',stroke=c,w=1.5,op=.72)
   else:
    self.path('M226 385 Q306 312 363 294 Q384 336 494 385Z',b,op=.62)
    self.rect(462,196,37,85,a,b,1)
    self.poly([(451,196),(480,162),(511,196)],a,c,1)
 
 def render(self,category):
  self.emit('<svg xmlns="http://www.w3.org/2000/svg" width="720" height="480" viewBox="0 0 720 480" role="img" aria-label="'+html.escape(self.name+' — '+self.subject,quote=True)+'">')
  self.emit(f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{self.bg}"/><stop offset="1" stop-color="{self.mid}"/></linearGradient><radialGradient id="glow"><stop stop-color="{self.ac}" stop-opacity=".74"/><stop offset="1" stop-color="{self.ac}" stop-opacity="0"/></radialGradient><radialGradient id="sphere" cx=".32" cy=".25"><stop stop-color="{self.hi}"/><stop offset=".45" stop-color="{self.ac}"/><stop offset="1" stop-color="{self.bg}"/></radialGradient><radialGradient id="warm"><stop stop-color="#fff2cf"/><stop offset=".55" stop-color="#f28d58"/><stop offset="1" stop-color="#4a2336"/></radialGradient><clipPath id="scene"><rect width="720" height="387"/></clipPath></defs>')
  self.emit('<g clip-path="url(#scene)">');self.background()
  if self.kind=='flame':
   for i in range(11):
    x=103+i*47;h=self.r.randrange(90,272);y=377-h
    self.path(f'M{x-39} 387 Q{x-86} {y+90} {x} {y} Q{x+12} {y+68} {x+28} {y+44} Q{x+81} 313 {x+48} 387Z',self.ac if i%3 else self.mid,self.hi,.9,.45+i*.035)
   self.glow(360,290,150)
  elif self.kind=='magic':self.kind='ward';self.energy()
  elif self.kind in ['orbit','planet','eclipse','observatory','comet','clock','lightning','stormcloud','beam','velocity','impact','charge','absorb','gravity','fracture','ward','portals','defense','phase','illusion','mind','sound','string','duality','repair','fluid','petals','web','branches','thorn']:self.energy()
  elif self.kind in ['crystal','metal','magnet','scale','blocks','circuit','machine','grid','tactics','target','maze','book']:self.technical()
  else:self.scenery()
  self.focal_subject(category)
  self.emit('</g>')
  # Single caption area, with real item name and concise visual subject.
  self.rect(0,387,720,93,self.bg)
  self.line([(22,388),(698,388)],self.ac,1.8,.8)
  title=self.name;size=min(31,max(17,int(1030/max(len(title),1))))
  esc=lambda s:html.escape(s,quote=True)
  self.emit(f'<text x="24" y="427" fill="{self.hi}" font-family="Georgia,serif" font-size="{size}" font-weight="700">{esc(title)}</text>')
  self.emit(f'<text x="25" y="452" fill="{self.ac}" font-family="monospace" font-size="13" letter-spacing=".25">{esc(self.subject)}</text>')
  self.rect(10,10,700,460,'none',self.ac,1,.47,3)
  self.emit('</svg>')
  return ''.join(self.a)+'\n'

def main():
 rows=json.loads((ROOT/'docs/artwork-licenses.json').read_text())
 records_path=ROOT/'tools/original-concepts.json';records=json.loads(records_path.read_text())
 selected={k for k,e in rows.items() if e['category'] in ('marvel','anime','pokemon','games')}
 if set(MAP)!=selected:raise ValueError(f'Missing {sorted(selected-set(MAP))}, unexpected {sorted(set(MAP)-selected)}')
 n=0
 for key,(kind,pal,subject) in MAP.items():
  if rows[key]['status']=='verified-third-party':continue
  if key in records and records[key].get('source')!='tools/build-entertainment-art.py':continue
  category,name=key.split('|',1);filename=hashlib.sha256((key+'|editorial-svg53').encode()).hexdigest()[:20]+'.svg'
  (OUT/filename).write_text(Card(name,kind,pal,subject).render(category))
  records[key]={'asset':filename,'creator':'DraftRoom / original editorial vector illustration','license':'Original programmatic artwork; no third-party source artwork','source':'tools/build-entertainment-art.py','evidence':'Item-specific, hand-selected thematic subject and procedural SVG primitives; no image model, reference images, official art, protected character likenesses or logos.','creationPromptSummary':subject,'verificationDate':'2026-12-14','rightsNotes':'Nonofficial thematic art; not a depiction of the character or a screenshot.'}
  n+=1
 records_path.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
 print('Original entertainment SVGs:',n)
if __name__=='__main__':main()
