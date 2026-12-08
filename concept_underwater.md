# Directions for your concept

> An underwater game with vivid colours and pleasant environments near the surface, getting darker and a bit
> spooky as you go deeper. It uses small voxels visually; whether they are actually editable or only visual is
> open. Genre, mechanics, lore and the rest are open too.

Two versions, four directions each, in random order. Read both, then pick the version you would rather build from, and the one or two directions you would actually pursue. The key is in `concept_underwater_key.md`.

## Version 1

### Hollow Reef: carve a home into the seabed

**Hook:** I'm building a house into the seafloor, and every night I dig it deeper.

**Genre and loop:** First-person survival-crafting with base-building. Minute to minute you swim out, mine voxel ore and coral, harvest kelp for air and food, then return to extend your base. Each session is one or two day cycles: a morning dive, an afternoon of building, and a night spent sealed in, because the surface fish leave and the dark things come up. You end with one new room, one new tool, or one new reef patch.

**The descent:** Depth is gated by what you can build. Each voxel material has a pressure rating: sand-brick holds to 30 m, glass-kelp composite to 80 m, and so on up to about 6 tiers. Deeper rooms need more power for lamps and air scrubbers, and sunlight stops reaching your plants. You must ferry a power line down in stages. Below 100 m currents push you around and nothing grows, so the base becomes an outpost you supply from above.

**Voxels:** Fully editable and central. You tunnel, flood, drain and wall off chambers. Water only simulates inside sealed rooms, which keeps it cheap. A breach floods a room in seconds. You can also reshape the reef: terrace it into farms, or dig a trench to funnel fish into a trap.

**Lore:** You are the last keeper of a reef-farming station after the surface crews were evacuated. The station's lower levels were sealed from the inside. Down there is a drowned second farm that was never on the plans. It grew a luminous crop that fed on light, and that is why the water gets darker the closer you get.

**Progression and ending:** The base grows from 1 pod to a 20-room complex. You unlock 6 pressure tiers and 3 vehicles (a sled, a pod and a rig). It ends at the trench floor, where you choose to relight the crop or flood and seal it forever.

**Closest games:** Subnautica, Raft and Stranded Deep. Those are fixed-terrain games where you build on top of the world. Here the world itself is the building material, so the base is carved into the terrain and the terrain is part of the defence.

**Biggest risk:** Survival-crafting underwater is crowded, and editable voxels can drift into a generic sandbox. Cheap test: build a 2-week prototype of carving, sealing and flooding one room, then watch whether testers keep digging for 20 minutes without being told to.

### Cut and Carry: wreck salvage with a torch and a clock

**Hook:** I'm taking a sunken ship apart piece by piece before my air runs out.

**Genre and loop:** Solo physics-sandbox contract game. Each contract is a wreck: a cargo hauler, a ferry, a research barge. You scout it for 2 minutes with a lamp, mark the loot, then plan your cuts. You slice with a torch, rig lift-bags to chunks, and haul them to your boat before air or the tide window runs out. A dive lasts 10 to 15 minutes. Between dives you spend payment on tools and read the next contract.

**The descent:** The jobs are depth bands, and each band changes how you cut. In shallow bands wrecks are wood and thin hull plate, and you can cut freely. Deeper wrecks are thick steel with sealed compartments. Cold slows the torch, silt clouds your view whenever you cut, and chunks above a certain weight need 2 or 3 lift-bags or they drag you down. In the last bands the wrecks are older than the ship you came in.

**Voxels:** Fully destructible, and the whole game rests on it. Any chunk you cut free becomes its own object with its own weight and buoyancy. Loose parts fall, snap cables and collapse corridors. Because every wreck can be cracked open several ways, players can invent their own routes and share them.

**Lore:** You are a licensed salvager working for a lien company that pays per tonne. The early wrecks carry crew logs. Deeper down the hulls are from ships that never sailed, and some of them are warm. The company wants you to stop reading the logs. The deeper wrecks are darker because something is steadily pulling them down.

**Progression and ending:** About 30 contracts across 6 depth bands. You unlock torches, winches, a cutting rig and a small sub, and you pay off a debt. It ends with a final contract to raise the biggest wreck of all, or to cut it loose.

**Closest games:** Teardown, Dave the Diver and Raft. Teardown has planned destruction on land, and the other two have underwater loops built around gathering. This is planned destruction with buoyancy and an air clock.

**Biggest risk:** Performance and clarity: thousands of free-floating voxel chunks can look chaotic and run badly. Cheap test: grey-box one wreck of 50,000 voxels with buoyancy and check frame rate and whether a first-time player can plan a cut within 3 minutes.

### Strata: read the drowned city layer by layer

**Hook:** I'm investigating a sunken town by brushing away the seabed, and the deeper I dig the further back in time I go.

**Genre and loop:** First-person investigation game. You dive each site, brush or suction away sediment to uncover objects, scan them, and pin them to a evidence board in your boat. You then link clues into statements about who lived there and what happened. A site takes about 45 minutes and finishes with a written theory that the game checks.

**The descent:** Depth is time. Shallow sites are 20 years old: bright, with plastic and cars. Mid sites are centuries old, with dim light, clay and timber. The deepest sites are older than any record. Tools get weaker as you go: the lamp narrows to a cone, the brush must be used slowly, and the sea gets noisy enough that you navigate by sound. Clues become less direct and start to contradict each other.

**Voxels:** Editable but subtractive: you uncover, you don't build. Sediment forms visible layers, so stratigraphy is a puzzle in itself: what is on top came later. Artefacts break into voxel fragments that you reassemble on a bench. Digging carefully preserves clues and rough digging destroys them, which makes the voxels part of the mystery.

**Lore:** You are an investigator hired to find why a dive crew vanished. Their trail leads to a coastal town that drowned in a single night. Under it is an older settlement, and under that something older that the town knew about. It gets darker because each layer is a record someone chose to bury.

**Progression and ending:** 7 sites, about 60 clues per site, and 3 tool upgrades. The ending is nonlinear: you can reach one of 3 conclusions, and the board accepts any theory that the evidence supports.

**Closest games:** Return of the Obra Dinn, Subnautica and Outer Wilds. Obra Dinn has deduction without a world to dig through, Subnautica has the mood without a mystery, and Outer Wilds has exploration-driven discovery. This makes the dig the investigation.

**Biggest risk:** Story-driven voxel games have sold poorly, and deduction needs clues readable at voxel scale. Cheap test: paper-prototype one site with clue cards, then give testers a 3D mock of one dig and see whether they can solve it with no hints.

### Four in a Bell: a co-op drilling sub that goes down

**Hook:** Four of us crew a drilling submarine, and each of us has a different emergency.

**Genre and loop:** Online co-op, run-based extraction action for 1 to 4 players. Roles are pilot, driller, engineer and lamp operator. A run lasts 20 to 25 minutes. You descend in a drill-sub, bore through voxel rock to reach cargo pockets, grab what you can carry, and return before hull stress breaks the sub. Between runs you spend your haul at the dock on sub upgrades and a next-depth permit.

**The descent:** There are 8 depth bands. At each, the lamp range shrinks, so the lamp operator must call out what is ahead. Hull stress rises and the engineer must patch leaks. Below 60 m, creatures follow drill noise, so the driller must choose between speed and being heard. At the bottom bands you can't talk freely, because the hull mic picks up what is outside.

**Voxels:** Editable by drilling only. Your tunnels are the map and the escape route. A tunnel that opens into a water pocket floods the sub, so the driller reads rock colour for danger. Collapses seal your way back. Every run produces a different tunnel network that you both remember and fear.

**Lore:** You are a contract crew drilling for a company that won't say what it wants. Rock turns from coral limestone to glassy black stone. At the bottom is something that sleeps, and its faint light dimmed the sea around it. Drilling is waking it.

**Progression and ending:** You unlock 3 sub hulls, 5 drill heads and 8 permits. Crew gear is cosmetic. A campaign of 8 bands ends in a final run to the sleeper, and a repeatable 'deep dive' mode lets teams chase depth records.

**Closest games:** Barotrauma, Deep Rock Galactic and Lethal Company. Barotrauma is crew-driven but not voxel and is hard to learn, and the others are co-op extraction games on land. This one has a short-run underwater crew game with terrain you cut yourself.

**Biggest risk:** It needs friends, voxel edits must sync over the network, and the roles must all be fun. Cheap test: a solo prototype with a 2-role bot crew, then a night with 3 friends to see whether they are laughing or shouting within 10 minutes.

## Version 2

### Lantern Line: a salvage roguelite in a drowned city

**Hook:** Dive into a sunken city on a rope with one lantern, grab what you can carry, and get back up before your air or light gives out.

**Genre and loop:** Roguelite dive-and-return. A dive takes 8 to 12 minutes. You swim through a layout assembled from about 60 hand-built rooms, cut loot free with a pry bar, and decide when to turn back. Carried loot slows you down. On the surface you sell it, repair your rig and buy one upgrade. A full run is 5 depth zones. Expect 15 to 20 dives to finish.

**The descent:** Each zone changes the rules. Zone 1 has no threats and cheap air. Zone 2 adds currents that push you off your line. Zone 3 shrinks your lantern radius by half and some creatures follow light. Zone 4 cuts the tether, so you drop marker buoys to find your way back. Zone 5 drains air twice as fast and has almost no ambient light, so you navigate by the glow of salvage and creatures.

**Voxels:** Visual only. Voxels at 1/16 m make wrecks, coral and fish look dense and glittery, and they allow cheap per-voxel light falloff. Because nothing is editable, rooms can be hand-authored and tuned, and you can fit hundreds of animated voxel creatures on screen. Wrecks shed cosmetic debris when you pry them. That makes the game feel physical without any simulation cost.

**Lore:** You are a licensed scavenger working a coastal city that sank in stages over a century. Shallow districts are bright and overgrown. Deeper districts are older and still have working street lights. The lights are an evacuation system waiting for a signal. It gets darker because you are moving back in time, toward the first district to flood.

**Progression and ending:** Upgrades are a longer tether, a wider lantern, bigger lungs, a second hand-held tool and a pressure suit. Each one opens a zone. In zone 5 you reach the central pump station. You can restart it, which drains the city and ends your trade, or leave it and keep diving. Both options end the run.

**Closest games:** Dredge has the same risk-versus-return loop but is a surface-boat game. Subnautica has the depth fear but is long-form survival. Spelunky has the short-run structure. This one is a short-session roguelite where darkness is the main resource.

**Biggest risk:** Without tension, rooms are just loot piñatas. Cheap test: grey-box one 3-minute dive with a draining light and a single follow-the-light creature. See whether testers turn back early out of fear rather than boredom.

### Slow Reef: an ecosystem garden you plant downward

**Hook:** Plant a reef one voxel at a time and watch colour spread into water that was dead.

**Genre and loop:** Ecosystem builder with light management. You swim a small plot and place coral, sponge, kelp and seagrass voxels. Each follows growth rules based on light, current and neighbours. Minute to minute you place, prune and redirect. Each session is one tide of about 15 minutes. Growth runs forward and you review what lived. Fish species move in when habitat conditions are met. There are 24 species to attract, and each one changes the reef, for example by grazing algae or fertilising sand.

**The descent:** You start at 5 m and work downward through 4 bands. The first band uses sun-fed coral. The second needs filter feeders and current channels. The third has almost no light, so you place glowing bacteria mats and lamp-sponges as a power source. The fourth is chemical vents, where life grows from heat. Growth slows with depth, so the game goes from fast, forgiving gardening to slow planning where one wrong placement costs several tides.

**Voxels:** Fully editable and central. Every voxel is a cell with state: species, health, light received. Terrain can also be sculpted. The editable world buys you emergent reefs, shareable designs, and a visible record of every decision. Cost: a 64x64x64 active area at a time.

**Lore:** You are the last keeper of a seed station on the shelf edge. Below the reef is a dead zone where colour was stripped away. At the bottom, something called the Pale feeds on light and colour. It gets darker because each band is closer to it, and dead zones are its feeding marks.

**Progression and ending:** You unlock species, tools like a current-shaper, and bigger plots. The ending comes when three living corridors connect the surface to the trench floor. You then choose to starve the Pale of light by sealing it in, or to give it a reef of its own and see what it does.

**Closest games:** Terraria-style builders have editing but no living simulation. Abzu has the look but no systems. Equilinox has ecosystem growth but is not a depth journey. This one makes depth the difficulty curve for gardening.

**Biggest risk:** It could feel like chores or be unreadable. Cheap test: a 32x32x32 grid with 4 species and 3 growth rules, run with no art. See whether people keep tweaking for 20 minutes.

### Depth Report: a one-dive photography mystery

**Hook:** You photograph every creature on a single dive to the bottom, and the photos start to show things you never saw.

**Genre and loop:** Linear first-person exploration puzzle, about 5 hours. In each area you find a creature, study how it behaves, and set up the shot. Examples are luring a school into a spiral, waiting for a jelly to flare, or blocking the current so a flatfish surfaces. There are 40 target species. At each checkpoint you develop film in a darkroom booth, and the pictures give clues for the next area.

**The descent:** The camera is the main change. In the sunlit shallows you shoot in daylight and the puzzles are about patience. Mid-depth needs flash, which wakes some creatures and makes others flee. Below that the camera gets an infrared lens, so you see things your eyes cannot, and you can only take those shots when the lights are off. Puzzles move from watching animals to deciding what you are willing to wake.

**Voxels:** Visual only, with scripted exceptions. Voxel creatures and scenery are authored by hand, which keeps the puzzles exact and the developed photos readable at 1/16 m detail. Set pieces shatter on cue, such as a wall of coral falling into cubes. These are scripted, not simulated.

**Lore:** You are an assistant continuing a survey after your mentor stopped replying from the bottom station. You carry her field notes. Early on, her notes are cheerful. By the third depth band, her handwriting changes. In your photos, a figure keeps appearing in the background, a little closer each time. It gets darker because her notes lead you into the places she stopped writing about.

**Progression and ending:** You gain 4 lenses and a stabilised rig. The film archive fills like a collection. The ending is one final photo of the bottom station. You choose what to include in the frame. 3 endings follow, depending on which photos you kept.

**Closest games:** Pokémon Snap has the creature-photo loop but no dread. Abzu has the look and the mood but no puzzles. Fatal Frame has the camera as a way to see what is hidden but is on land. This one uses a camera as the tool that shifts between safe and unsafe seeing.

**Biggest risk:** The puzzles could be solved by spamming the shutter. Cheap test: build one creature puzzle in grey-box and see whether players work it out by watching, not by guessing.

### Shaft: dig down, build up, hold the line

**Hook:** Drill a shaft through the seabed to the bottom of the ocean, build a base inside it, and hold off what lives below as it tunnels toward you.

**Genre and loop:** Mining base-builder with defence. A day is 6 minutes of digging in a drill-sub, then you return to build. Night is a 3-minute wave of creatures coming through the voxels. You carry ore up, spend it on rooms (pump, workshop, bunk, lamp, turret), and seal or open tunnels to steer attackers. A session is 3 to 4 day-night cycles. A full game is about 25 cycles.

**The descent:** The seabed has 6 strata. Soft sand collapses and floods if you dig unsupported. Clay holds tunnels. Rock needs a better drill. Hot rock adds heat that damages the hull. Pressure forces hull upgrades every layer, and flooding speeds up. At the third stratum the creatures stop swimming in from outside and start tunnelling up from beneath. They dig in your shaft, so layout becomes the defence.

**Voxels:** Fully editable and the game rests on it. Water flows through new tunnels and floods rooms. Unsupported ceilings collapse. You can drown attackers by opening a wall, or cut off a flooded room with a door. This buys you emergent defence puzzles but costs real performance. Budget a limited active area of about 200,000 voxels, plus simple water rules in 8 levels.

**Lore:** You lead a crew of 4 hired to bore a survey shaft for a company that stopped answering the radio. The surface layers are sandy and bright. Below is a hollow lit from beneath, and the creatures are workers from an older dig. It gets darker because the company's earlier shaft is under yours, and your crew's lamps are the only light left.

**Progression and ending:** Crew members level in digging, building or fighting. Each can die permanently. The ending is breaking through at about 400 m. You can flood the hollow to seal it, or open it to the surface.

**Closest games:** Terraria and Dig or Die have digging and building but not flooding as the main threat. Dome Keeper has the dig-and-defend loop but no sea. This one makes water and collapse the weapons.

**Biggest risk:** Water simulation could be too costly or confusing. Cheap test: prototype a 200,000-voxel grid with flooding and collapse only, then see whether testers find ways to use it that you did not plan.
