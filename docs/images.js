'use strict';
window.DraftImages=(()=>{
 function local(category,name){
  const file=window.DraftArtwork?.[category+'|'+name];
  return typeof file==='string'&&/^(?:[a-f0-9]{20}\.(?:webp|svg)|verified-[a-z0-9-]+\.webp)$/.test(file)?'./artwork/'+file:null;
 }
 const failed=new Set();
 function url(category,name){
  const fallback=local(category,name), art=window.DraftReleaseArt;
  if(!fallback||!art?.enabled||!(category==='movies'||category.startsWith('music'))||fallback.includes('verified-print-'))return fallback;
  const item=art.items[name],src=item?.[0];
  if(!item||(item[2]==='poster')!==(category==='movies')||failed.has(src))return fallback;
  return /^https:\/\/upload\.wikimedia\.org\/wikipedia\/en\/[a-f0-9]\/[a-f0-9]{2}\/[^/?#]+\.(jpg|jpeg|png|webp)$/i.test(src)?src:fallback;
 }
 function recover(img,category,name){
  const fallback=local(category,name);
  if(!fallback||img.getAttribute('src')===fallback)return false;
  failed.add(img.getAttribute('src'));img.src=fallback;return true;
 }
 function show(el,category,name,desc='',compact=false){
  if(!el||!name)return;
  const src=url(category,name);
  if(src){const img=document.createElement('img');img.alt='Artwork for '+name;img.decoding='async';if(compact)img.loading='lazy';img.referrerPolicy='no-referrer';img.addEventListener('error',()=>recover(img,category,name),{once:true});img.src=src;el.replaceChildren(img);el.hidden=false;return;}
  // Host-created categories are not built-in assets. Never send their private text to image services.
  const card=document.createElement('div');card.className='art-card art-custom'+(compact?' compact':'');
  const label=document.createElement('strong');label.textContent=name;const detail=document.createElement('span');detail.textContent=desc||'Custom item';card.append(label,detail);el.replaceChildren(card);el.hidden=false;
 }
 const movieNotes=new Map([
  [
    "10 Things I Hate About You",
    "A high-school take on The Taming of the Shrew"
  ],
  [
    "12 Angry Men",
    "One juror holds out against eleven"
  ],
  [
    "2001: A Space Odyssey",
    "HAL 9000 aboard Discovery One"
  ],
  [
    "A Beautiful Mind",
    "Russell Crowe as mathematician John Nash"
  ],
  [
    "A Quiet Place",
    "Starring Emily Blunt"
  ],
  [
    "Alien",
    "Sigourney Weaver aboard the Nostromo"
  ],
  [
    "Aliens",
    "Ripley returns to LV-426 with a squad of Marines"
  ],
  [
    "Apollo 13",
    "Starring Tom Hanks"
  ],
  [
    "Arrival",
    "Starring Amy Adams"
  ],
  [
    "Avatar",
    "Starring Sam Worthington"
  ],
  [
    "Avatar: The Way of Water",
    "Starring Zoe Saldaña"
  ],
  [
    "Avengers: Endgame",
    "One last chance to reverse the snap"
  ],
  [
    "Avengers: Infinity War",
    "Starring Josh Brolin"
  ],
  [
    "Barbie",
    "Starring Margot Robbie"
  ],
  [
    "Black Panther",
    "T’Challa returns to Wakanda"
  ],
  [
    "Black Panther: Wakanda Forever",
    "Starring Letitia Wright"
  ],
  [
    "Blade Runner 2049",
    "Officer K searches for Rick Deckard"
  ],
  [
    "Captain America: The Winter Soldier",
    "Starring Chris Evans"
  ],
  [
    "Cars",
    "Lightning McQueen gets stuck in Radiator Springs"
  ],
  [
    "Casablanca",
    "Rick and Ilsa reunite at Rick’s Café Américain"
  ],
  [
    "Catch Me If You Can",
    "Starring Leonardo DiCaprio"
  ],
  [
    "Clueless",
    "Starring Alicia Silverstone"
  ],
  [
    "Coco",
    "Miguel crosses the marigold bridge"
  ],
  [
    "Crazy Rich Asians",
    "Starring Constance Wu"
  ],
  [
    "Creed",
    "Starring Michael B. Jordan"
  ],
  [
    "Deadpool & Wolverine",
    "Starring Ryan Reynolds"
  ],
  [
    "Despicable Me",
    "Gru adopts three girls and plots to steal the moon"
  ],
  [
    "Doctor Strange",
    "Starring Benedict Cumberbatch"
  ],
  [
    "Dune",
    "Paul Atreides arrives on Arrakis"
  ],
  [
    "Dune: Part Two",
    "Starring Timothée Chalamet"
  ],
  [
    "Dunkirk",
    "The evacuation by land, sea and air"
  ],
  [
    "E.T.",
    "Starring Drew Barrymore"
  ],
  [
    "Encanto",
    "Mirabel and the Madrigals’ magical house"
  ],
  [
    "Fantastic Mr. Fox",
    "Three farmers take on a family of foxes"
  ],
  [
    "Fast Five",
    "Starring Vin Diesel"
  ],
  [
    "Ford v Ferrari",
    "The 24 Hours of Le Mans, 1966"
  ],
  [
    "Forrest Gump",
    "A life story told from a Savannah bus stop"
  ],
  [
    "Frozen",
    "Elsa plunges Arendelle into winter"
  ],
  [
    "Gladiator",
    "Maximus fights his way back to Rome"
  ],
  [
    "Good Will Hunting",
    "Starring Robin Williams"
  ],
  [
    "Guardians of the Galaxy",
    "Star-Lord steals an orb on Morag"
  ],
  [
    "Guardians of the Galaxy Vol. 3",
    "The crew races to save Rocket"
  ],
  [
    "Harry Potter and the Deathly Hallows – Part 2",
    "Starring Daniel Radcliffe"
  ],
  [
    "Harry Potter and the Prisoner of Azkaban",
    "Sirius Black escapes from Azkaban"
  ],
  [
    "Harry Potter and the Sorcerer's Stone",
    "Harry’s first year at Hogwarts"
  ],
  [
    "Hidden Figures",
    "Starring Taraji P. Henson"
  ],
  [
    "Home Alone",
    "Kevin defends the house from the Wet Bandits"
  ],
  [
    "How to Train Your Dragon",
    "Hiccup and Toothless on the island of Berk"
  ],
  [
    "Howl's Moving Castle",
    "Sophie seeks a cure for a curse in a moving castle"
  ],
  [
    "Inside Out",
    "Joy and Sadness get lost in Riley’s memories"
  ],
  [
    "Inside Out 2",
    "Anxiety takes over at hockey camp"
  ],
  [
    "Iron Man",
    "Starring Robert Downey Jr."
  ],
  [
    "Jaws",
    "A great white off the coast of Amity Island"
  ],
  [
    "Knives Out",
    "Starring Daniel Craig"
  ],
  [
    "Kung Fu Panda",
    "Po becomes the Dragon Warrior"
  ],
  [
    "Kung Fu Panda 2",
    "Po faces Lord Shen in Gongmen City"
  ],
  [
    "La La Land",
    "A pianist and an aspiring actress in Los Angeles"
  ],
  [
    "Legally Blonde",
    "Starring Reese Witherspoon"
  ],
  [
    "Little Women",
    "Starring Saoirse Ronan"
  ],
  [
    "Logan",
    "Hugh Jackman as an aging Wolverine"
  ],
  [
    "Mad Max: Fury Road",
    "Starring Charlize Theron"
  ],
  [
    "Mean Girls",
    "Starring Rachel McAdams"
  ],
  [
    "Memento",
    "Starring Guy Pearce"
  ],
  [
    "Minions",
    "Kevin, Stuart and Bob search for a new boss"
  ],
  [
    "Mission: Impossible – Fallout",
    "Starring Tom Cruise"
  ],
  [
    "Moana",
    "A voyage to return the heart of Te Fiti"
  ],
  [
    "Moneyball",
    "Starring Brad Pitt"
  ],
  [
    "Monsters, Inc.",
    "A little girl slips through a closet door"
  ],
  [
    "Ocean's Eleven",
    "Three Las Vegas casinos, one heist"
  ],
  [
    "Oppenheimer",
    "Cillian Murphy as J. Robert Oppenheimer"
  ],
  [
    "Parasite",
    "Starring Song Kang-ho"
  ],
  [
    "Pirates of the Caribbean: The Curse of the Black Pearl",
    "Starring Johnny Depp"
  ],
  [
    "Pride & Prejudice",
    "Elizabeth Bennet meets Mr. Darcy"
  ],
  [
    "Princess Mononoke",
    "Ashitaka is caught between the forest and Iron Town"
  ],
  [
    "Raiders of the Lost Ark",
    "Harrison Ford as Indiana Jones"
  ],
  [
    "Ratatouille",
    "Remy takes over a Paris kitchen"
  ],
  [
    "Return of the Jedi",
    "Han Solo and the rebels on Endor"
  ],
  [
    "Rocky",
    "Starring Sylvester Stallone"
  ],
  [
    "Shrek",
    "A swamp, a talking donkey and a deal with Lord Farquaad"
  ],
  [
    "Shrek 2",
    "Dinner with the in-laws in Far Far Away"
  ],
  [
    "Soul",
    "A jazz pianist gets his big break in New York"
  ],
  [
    "Spider-Man 2",
    "Starring Tobey Maguire"
  ],
  [
    "Spider-Man: Across the Spider-Verse",
    "Miles Morales goes up against the Spider Society"
  ],
  [
    "Spider-Man: Into the Spider-Verse",
    "Miles Morales takes the leap in Brooklyn"
  ],
  [
    "Spider-Man: No Way Home",
    "Starring Tom Holland"
  ],
  [
    "Spirited Away",
    "Chihiro takes a job in a bathhouse for spirits"
  ],
  [
    "Star Wars: A New Hope",
    "Luke Skywalker leaves Tatooine"
  ],
  [
    "Suzume",
    "A journey across Japan to close mysterious doors"
  ],
  [
    "Terminator 2: Judgment Day",
    "Starring Arnold Schwarzenegger"
  ],
  [
    "The Avengers",
    "The Battle of New York"
  ],
  [
    "The Batman",
    "Starring Robert Pattinson"
  ],
  [
    "The Bourne Identity",
    "Starring Matt Damon"
  ],
  [
    "The Devil Wears Prada",
    "Starring Meryl Streep"
  ],
  [
    "The Empire Strikes Back",
    "The Battle of Hoth and a duel in Cloud City"
  ],
  [
    "The Fast and the Furious",
    "Starring Paul Walker"
  ],
  [
    "The Godfather",
    "Michael Corleone joins the family business"
  ],
  [
    "The Godfather Part II",
    "Al Pacino as Michael Corleone"
  ],
  [
    "The Grand Budapest Hotel",
    "Starring Ralph Fiennes"
  ],
  [
    "The Greatest Showman",
    "Hugh Jackman as P. T. Barnum"
  ],
  [
    "The Green Mile",
    "Starring Michael Clarke Duncan"
  ],
  [
    "The Hunger Games",
    "Katniss volunteers in her sister’s place"
  ],
  [
    "The Hunger Games: Catching Fire",
    "The victors return for the Quarter Quell"
  ],
  [
    "The Imitation Game",
    "Benedict Cumberbatch as Alan Turing at Bletchley Park"
  ],
  [
    "The Incredibles",
    "A family of superheroes in hiding"
  ],
  [
    "The Iron Giant",
    "A boy befriends a robot in 1950s Maine"
  ],
  [
    "The Karate Kid",
    "Starring Ralph Macchio"
  ],
  [
    "The King's Speech",
    "Starring Colin Firth"
  ],
  [
    "The Lego Movie",
    "Emmet and the Piece of Resistance"
  ],
  [
    "The Lord of the Rings: The Fellowship of the Ring",
    "Starring Elijah Wood"
  ],
  [
    "The Lord of the Rings: The Return of the King",
    "Frodo and Sam approach Mount Doom"
  ],
  [
    "The Lord of the Rings: The Two Towers",
    "The battle for Helm’s Deep"
  ],
  [
    "The Martian",
    "Mark Watney is stranded on Mars"
  ],
  [
    "The Matrix",
    "Starring Keanu Reeves"
  ],
  [
    "The Mummy",
    "Starring Brendan Fraser"
  ],
  [
    "The Notebook",
    "Noah and Allie’s summer in South Carolina"
  ],
  [
    "The Parent Trap",
    "Starring Lindsay Lohan"
  ],
  [
    "The Polar Express",
    "A Christmas Eve train to the North Pole"
  ],
  [
    "The Prestige",
    "Two rival magicians. One impossible trick."
  ],
  [
    "The Princess Bride",
    "Westley’s quest to rescue Buttercup"
  ],
  [
    "The Pursuit of Happyness",
    "Starring Will Smith"
  ],
  [
    "The Shawshank Redemption",
    "Andy and Red inside Shawshank Prison"
  ],
  [
    "The Sixth Sense",
    "Starring Bruce Willis"
  ],
  [
    "The Social Network",
    "Starring Jesse Eisenberg"
  ],
  [
    "The Sound of Music",
    "Maria and the von Trapp family in Salzburg"
  ],
  [
    "The Super Mario Bros. Movie",
    "Two Brooklyn plumbers enter the Mushroom Kingdom"
  ],
  [
    "The Truman Show",
    "Starring Jim Carrey"
  ],
  [
    "The Wild Robot",
    "A stranded robot raises a gosling"
  ],
  [
    "The Wizard of Oz",
    "Dorothy follows the yellow brick road"
  ],
  [
    "Thor: Ragnarok",
    "Starring Chris Hemsworth"
  ],
  [
    "Titanic",
    "Jack and Rose on the ship’s maiden voyage"
  ],
  [
    "Top Gun: Maverick",
    "Starring Tom Cruise"
  ],
  [
    "Toy Story",
    "A space ranger takes the cowboy’s place"
  ],
  [
    "Toy Story 3",
    "The toys get sent to Sunnyside Daycare"
  ],
  [
    "Transformers",
    "Starring Shia LaBeouf"
  ],
  [
    "Up",
    "A house lifted by balloons, bound for Paradise Falls"
  ],
  [
    "WALL-E",
    "Earth’s last trash compactor meets EVE"
  ],
  [
    "Whiplash",
    "A jazz drummer under Terence Fletcher’s baton"
  ],
  [
    "Your Name",
    "Two strangers swap lives across Japan"
  ],
  [
    "Zootopia",
    "A rookie rabbit cop teams up with a fox"
  ]
]);
 function movieDetail(name,description=''){
  return movieNotes.get(name)||(/^(Screen classic|Widely recognized film)/.test(description)?'':description);
 }
 return {url,recover,show,movieDetail};
})();
