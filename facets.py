"""Hand-made mapping of Steam user tags to design facets.

Each kept tag becomes one "idea atom" in exactly one facet. Tags that describe
business model, quality, platform, adult content, software, or a specific
licensed IP are left out on purpose.
"""

FACETS = {
    "genre": """
        Action, Adventure, Simulation, Strategy, Puzzle, RPG, Arcade, Action-Adventure, Shooter,
        Platformer, Horror, Survival, 2D Platformer, Visual Novel, Point & Click, FPS, Rogue-like,
        Sandbox, Rogue-lite, Hidden Object, Management, Action RPG, Puzzle-Platformer, 3D Platformer,
        Sports, Bullet Hell, Shoot 'Em Up, Turn-Based Strategy, Survival Horror, Action Roguelike,
        Immersive Sim, Walking Simulator, Interactive Fiction, Choose Your Own Adventure, Racing,
        Turn-Based Tactics, Hack and Slash, Dungeon Crawler, JRPG, Top-Down Shooter, Text-Based,
        Precision Platformer, Clicker, Card Game, Life Sim, Tower Defense, Board Game, RTS,
        Third-Person Shooter, Dating Sim, Arena Shooter, Strategy RPG, Real Time Tactics, City Builder,
        Runner, Idler, Wargame, Beat 'em up, Tactical RPG, Metroidvania, Party-Based RPG, Souls-like,
        Twin Stick Shooter, 2D Fighter, CRPG, Rhythm, Card Battler, Match 3, Creature Collector,
        Space Sim, Grand Strategy, 3D Fighter, Farming Sim, Word Game, Mystery Dungeon, Solitaire,
        Colony Sim, Auto Battler, Spectacle fighter, Hero Shooter, Combat Racing, God Game,
        Character Action Game, Open World Survival Craft, Battle Royale, Looter Shooter, Action RTS,
        Escape Room, MMORPG, 4X, Roguelike Deckbuilder, Otome, Party Game, Political Sim,
        Boomer Shooter, Trading Card Game, On-Rails Shooter, MOBA, Traditional Roguelike, Medical Sim,
        Job Simulator, Roguevania, Pinball, Social Deduction, Mini Golf, Boss Rush, Incremental,
        Shop Keeper, Extraction Shooter, Musou, Bullet Heaven, Falling Blocks, Tile-Matching,
        Outbreak Sim, Hobby Sim, Automobile Sim, Fighting, Trivia, Sokoban, Tabletop, Desktop Companion,
        Golf, Football (Soccer), Basketball, Tennis, Baseball, Wrestling, Boxing, Skateboarding,
        Pool, Bowling, Cycling, Skiing, Snowboarding, Hockey, Motocross, BMX, Chess, Mahjong, Poker
        """,
    "mechanic": """
        Exploration, Combat, Physics, Character Customization, Building, Procedural Generation,
        Crafting, Resource Management, Base-Building, Stealth, Investigation, Turn-Based Combat,
        Perma Death, Collectathon, Time Management, Economy, Inventory Management, Loot, Deckbuilding,
        Grid-Based Movement, Parkour, Destruction, Automation, Swordplay, Trading, Mining, Hacking,
        Programming, Hunting, Fishing, Cooking, Agriculture, Farming, Time Manipulation, Bullet Time,
        Quick-Time Events, Gun Customization, Vehicular Combat, Driving, Flight, Sailing, Naval Combat,
        Archery, Sniper, Typing, Minigames, Diplomacy, Real-Time with Pause, Hex Grid, Class-Based,
        Level Editor, Dice, Gambling, Cleaning, Organizing, Decorating, Heist, Martial Arts,
        Music-Based Procedural Generation, Time Attack, Score Attack, Underground, Logic, Conversation, Tactical
        """,
    "setting": """
        Fantasy, Sci-fi, Space, Medieval, Futuristic, Zombies, Dark Fantasy, Nature, Historical,
        Post-apocalyptic, War, Military, Aliens, Robots, Demons, Cyberpunk, Supernatural, Modern,
        Dystopian, Cats, Alternate History, Mythology, Lovecraftian, World War II, Dragons, Steampunk,
        Underwater, Pirates, Ninja, Mechs, America, Dog, Dogs, Western, Vampire, Vampires, Dinosaurs,
        Snow, Cold War, Mars, Rome, Vikings, Werewolves, World War I, Spaceships, Submarine, Trains,
        Tanks, Horses, Superhero, Samurai, Wuxia, Xianxia, Zoo, Elf, Elves, Dwarf, Dwarves, Birds,
        Fox, Foxes, Capybaras, Animals, Naval, Science, Transportation, Assassin, Assassins, Jet,
        Motorbike, Bikes, Offroad, Magic
        """,
    "narrative": """
        Story Rich, Choices Matter, Multiple Endings, Mystery, Detective, Drama, Romance, Thriller,
        Psychological, Conspiracy, Political, Politics, Philosophical, Crime, Time Travel,
        Artificial Intelligence, Transhumanism, Faith, Capitalism, Villain Protagonist,
        Female Protagonist, Silent Protagonist, Lore-Rich, Nonlinear, Dynamic Narration, Narration,
        Dialogue Heavy, Narrative, Based On A Novel, Satire, Parody, Espionage, Illuminati, LGBTQ+,
        Episodic
        """,
    "tone": """
        Atmospheric, Cute, Funny, Relaxing, Dark, Difficult, Comedy, Violent, Gore, Emotional,
        Surreal, Psychedelic, Dark Humor, Fast-Paced, Mature, Dark Comedy, Cozy, Wholesome, Gothic,
        Unforgiving, Epic, Jump Scare, Immersive, Nostalgia, Blood, Experimental,
        Intentionally Awkward Controls, Memes, Family Friendly, Psychological Horror, Noir
        """,
    "aesthetic": """
        Pixel Graphics, Colorful, Stylized, Cartoony, Realistic, Anime, Hand-drawn, Minimalist,
        Cartoon, Retro, Old School, 1990's, 1980s, 2.5D, Abstract, Cinematic, Comic Book, Voxel, FMV,
        Great Soundtrack, Beautiful, Electronic Music, 8-bit Music, Rock Music, Ambient,
        Instrumental Music, Music, Electronic
        """,
    "structure": """
        First-Person, Third Person, Top-Down, Side Scroller, Isometric, VR, Open World, Linear, Short,
        Real-Time, Turn-Based, Singleplayer, Multiplayer, Co-op, PvP, PvE, Local Multiplayer,
        Online Co-Op, Local Co-Op, Massively Multiplayer, Team-Based, Competitive,
        Asynchronous Multiplayer, Split Screen, Co-op Campaign, 4 Player Local, Mouse only,
        Touch-Friendly, 6DOF, Asymmetric VR, 2D, 3D
        """,
}

# Umbrella tags that carry almost no design information. They stay in the
# models (they are real evidence) but are not offered as idea atoms.
UMBRELLA = {
    "Action", "Adventure", "Simulation", "Strategy", "RPG", "Arcade", "Action-Adventure",
    "Exploration", "Combat", "Story Rich", "Narrative", "Atmospheric", "Colorful", "Stylized",
}

# Facets that every sampled idea must fill, one atom each.
DEFAULT_IDEA_FACETS = ["genre", "mechanic", "setting", "narrative", "tone", "aesthetic"]


def tag_to_facet():
    out = {}
    for facet, block in FACETS.items():
        for tag in block.replace("\n", " ").split(","):
            tag = tag.strip()
            if not tag:
                continue
            if tag in out:
                raise ValueError(f"tag {tag!r} is in both {out[tag]} and {facet}")
            out[tag] = facet
    return out
