# Blind review

Sources are hidden. Rate each pitch, then run `python blind.py --score blind_review.md`.

---

## P01

#### Vigil of the Hundred Bells

**Logline:** As the last bell-warden of a besieged abbey, you carve holy sigils by mowing paths through the undead horde, then race across the walls to ring the bells before dawn fails to come.

**Core loop:**
- **Cleave:** Sweep through hundreds of drowned dead with a chained bell-hammer. Kills fill your Toll meter.
- **Carve:** At full Toll, a sigil outline appears on the courtyard floor. Trace it by sprinting and slashing *through* the crowd. Enemy density is the obstacle, and a clean trace detonates a screen-wide rite.
- **Ring:** Between surges, climb a bell tower while ghouls scale it behind you. Strike a rhythm pattern on the bell. Each missed beat lets a climber reach the platform.
- **Mend:** Choose which ward minigame to run on the wall: splice a burning rope, pick a reliquary lock, or relight lanterns in sequence. Whichever ward you skip collapses next wave.
- Survive seven waves per night. Each dawn unlocks a new sigil shape and a new bell rhythm.

**Story & setting:** The Mere-Abbey stands on a causeway in a black lake. Every night the drowned rise to reclaim it. The monks are dead. You are the novice who kept ringing. Each bell you restore wakes a dead brother's voice in the tower, and he tells you which wall will fall next. Some of the voices are lying.

**Ambience:** Rain-slick stone, peat smoke, and lanterns as the only warm color against blue-black water. Bronze tolls cut through layered moaning, and the rhythm of the bells drives the score. Bodies pile into the lake so the horde can climb them.

**Biggest risk:** Minigames could break combat flow and feel like chores. Test it with a graybox of one courtyard and one sigil, and compare how long players stay engaged against a version where the big attack triggers on a single button press.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P02

#### The Nine-Fifteen Regency

**Logline:** A timid dining-car pastry cook is crowned regent of an empire that lives on a never-stopping train, and must fight and flatter her way through the carriages, one fast-typed command at a time.

**Core loop:**
- Prose scrolls in real time as you advance car by car ("A velvet rabbit in a general's sash steps from the luggage rack. Its smile has too many teeth. Four paces."). Each line that passes brings threats closer.
- Type short verbs at speed: `shoot rabbit`, `duck`, `strafe left`, `reload`. Or switch to court verbs: `bow`, `offer tart`, `promise rail spur`, `name him baron`.
- Every courtier can be gunned down or bargained into an ally. Ammo is scarce. Favors are scarcer, and every promise is written into the Ledger, which comes due in later carriages.
- Find ticket-punch keys, secret compartments, and bigger guns (coal shovel, signal-flare cannon, the Empress's music-box blunderbuss) to clear the train toward the locomotive.
- Between runs, hold court in the throne car: spend the allies you won to reroute track, which reshapes the next run's carriage order.

**Story & setting:** The child-Empress has fallen into an enchanted sleep, and the Imperial Express must never stop, or the empire's borders fall where it halts. By succession law the crown passes to whoever is holding the royal spoon. That turns out to be Pim, the third pastry cook. Pim wants to bake and hide. The nine noble houses are plush, doll-faced animals with ceremonial bayonets, and each controls a carriage. They want her dead or useful.

**Ambience:** Black screen and cream serif text, with occasional hand-drawn ornaments on chapter cards. The only sound is the steady clack of rails, which speeds up as danger rises, plus a tinkling music box that plays one note slow whenever someone lies to you. Descriptions are nursery-rhyme sweet until they suddenly aren't: "the lamb's ribbon is wet."

**Biggest risk:** Reading speed may clash with shooter speed, so fights could feel like typing tests rather than combat. To test this cheaply, build one carriage as a browser prototype with ten verbs and adjustable scroll rates, then watch whether players lean forward or squint.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P03

#### The Unlocked Wing

**Logline:** An apprentice at a college of healing magic treats cursed patients by solving living solitaire layouts that shift in real time, and every cure removes a lock from the asylum for good.

**Core loop:**
- Each patient is a solitaire tableau: their curse is a scrambled column of symptom cards that must be ordered down to the bare "self" card.
- The layout runs live. New curse cards creep in from the deck every few seconds, so you ring the hand-bell to **pause**, queue moves and remedies, then release time and watch your orders play out.
- Solved patients are dealt to one of four foundation gates (Garden, Road, River, Home). They walk out, and a door, bar or shackle on the asylum map is permanently removed.
- Every move pattern you master can be written into an **Orderly's Rule**, a small automation that plays that move for you. Wards keep running slowly when you close the game.
- Come back to a ledger of overnight discharges, spend recovered "lucidity" on new rules, and reach locked wings that hold harder curses.

**Story & setting:** The Collegium of Lenitive Arts trains its apprentices in Saint Orrin's, a centuries-old hospital and asylum where the magically afflicted were shut away. Your tutor gives you one ward and one rule: no one leaves sedated, everyone leaves free. As doors fall away, patients you've discharged start wandering the open halls and gardens. Some stay to volunteer as orderlies, and some leave notes. The final wing has no lock at all, only a door no one has opened.

**Ambience:** Every element looks like a copperplate engraving or woodcut broadsheet: cross-hatched wards, cards printed like apothecary labels, marginal notes in iron-gall ink. The sound is a ticking clock, rustling linen, the pause bell, and distant birdsong that grows louder as walls come down.

**Biggest risk:** Automation could solve the puzzles for the player, leaving nothing to decide.
**Cheap test:** Prototype with paper cards and a kitchen timer, where one "orderly" player follows only written rules. Check whether the human still finds meaningful moves the rules can't make.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P04

#### Night Migration

**Logline:** A migratory beekeeper hauls hives across a failing 1970s farm belt at night, keeping each colony calm by holding a steady hum that matches its mood while carrying it through fields, ditches and loading docks.

**Core loop:**
- **Plan the route:** On a paper road map, choose which orchards to serve based on bloom calendars, frost warnings and how much fuel and sugar syrup you can afford.
- **Read the hive:** Press your ear to a box. Its buzz rises, falls or stutters, and you match it by holding a hum on the analog trigger or microphone. Pitch controls agitation and steadiness controls trust.
- **Carry and cross:** Lift hives by hand and walk them over uneven ground. Every stumble, dog bark or passing truck shifts the colony's pitch, so you re-tune mid-step or get stung, lose bees, or drop the box.
- **Place and pollinate:** Set hives in rows before dawn. By morning, fruit set and honey yield come back as cash, and the colony gains a trait such as calmer, louder or a queen ready to swarm.
- **Tend between drives:** Split colonies, requeen, treat mites and decide which weak hives to merge or abandon.

**Story & setting:** In 1974, Ada Brisk inherits her father's flatbed and 60 hives, along with his debts and contracts stretching from Texas citrus to Washington apples. Growers are switching to pesticides that make colonies erratic, and a rival contractor is undercutting her prices. Her father's habits survive in his handwritten notes on each box: "No. 12 hates the color yellow." Over one season, Ada decides whether to keep the operation going, sell to the rival, or release the strongest colonies wild.

At 3 a.m. in an almond orchard, a frost siren starts. Ada is halfway across a plank over an irrigation ditch with a 40-kilo box humming at a low G. An owl calls, the pitch slides upward, and she has to bring it down before her foot finds the bank.

**Ambience:** Sodium-lamp oranges and blue-black fields, seen mostly by flashlight and headlights. The soundscape is built from layered drones: hives, truck engine, power lines and Ada's own hum, mixed so that silence feels dangerous. The mood is tired and tender, the loneliness of night work.

**Biggest risk:** Holding a pitch while walking could feel like a tiring, fiddly mini-game rather than an intimate one. To test it cheaply, build a gray-box prototype with one hive, one ditch and one trigger-to-pitch mapping, then see whether players start humming aloud on their own.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P05

#### The Fen Peal

**Logline:** You lead six bell-ringers in a marsh church tower, and the order in which the bells sound is the only way to send news across a flooding fenland at night.

**Core loop:**
- **Read the marsh:** Climb to the belfry louvres, watch lantern signals and listen for distant towers' answering peals to learn what's happening: a boat lost, a dike breaching, a death in the next parish.
- **Compose:** In the ringing chamber, build a message as a sequence of "changes." Each change swaps adjacent bells, and the rules allow only certain swaps. Each pattern carries a meaning ("water rising from the east," "send the doctor") that the other villages have learned over generations.
- **Conduct:** Ring it live. Call out swaps on a rhythm track while six ringers pull ropes. Missed calls cause clashes that garble the message.
- **Tend the band:** Between peals, manage the ringers. Ruth's hands blister, old Abel drinks, and two brothers won't stand side by side. Their fatigue and grudges decide which bells you can trust in a long peal.
- **Hear the consequences:** At dawn, boats arrive or don't. Neighboring towers ring back confirmations or questions.

**Story & setting:** A fictional drained fen in the 1780s, held back by a failing sea wall that the landowners refuse to repair. You inherit the tower after the old ringing master drowns. Over one winter, the peals you send shape how the parishes respond to the coming flood: who evacuates, who believes the warning, and which village opens its church to the others. Late in the game, you discover that the old master was sending coded messages the landowners wanted silenced.

**Ambience:** The view stays mostly inside a cramped stone chamber: sallies swinging, a chalk tally board, frost on the window, and a single lantern. The bells are recorded true and loud, with each one slightly out of tune. Outside, the world exists mostly as distant answering bells, wind, and water lapping higher on the tower steps each week.

**Biggest risk:** The permutation rules could feel like abstract math homework rather than urgent communication under pressure. To test this cheaply, run a browser toy with six colored tiles where players swap adjacent pairs to reach a target row against a metronome, and see whether timing pressure makes it tense and satisfying before building anything else.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P06

#### Dead Man's Switch

**Logline:** Twelve kidnapped strangers fight a rail war across a sealed mountain freight network, and every captive who dies leaves their coat, scars and habits to whoever claims the body next.

**Core loop:**
- **Plan:** On a realistic switchyard map, route your armored locomotive, couple cars (flak, battering plow, decoy tanker), and set junction switches to trap rival trains.
- **Execute on the beat:** Resolution runs in real time, timed to the clack of wheels over rail joints. Orders landed on the beat (throwing a switch, firing a gun car, decoupling a burning car) get full effect. Off-beat orders stall. Tempo rises with speed, so going faster is stronger and harder to control.
- **Collide and claim:** Wrecks are left on the line. Reach one first and you take what the dead captive carried.
- **Inherit and customize:** Put on what you claimed. A welder's gloves give faster car repair. A gambler's tremor makes you fire early. A dead mother's photo gives a morale aura. Each item changes your conductor's look, stats and quirks, and you choose which traits to keep and which to burn off.
- **Lineage:** When you die, the next round starts with you playing your killer's captive or a new captive, carrying a "will" you wrote before you fell.

**Story & setting:** An abandoned trans-alpine freight system is rebroadcast as a show for unseen bidders. Captives wake chained in cabooses, and the only exit is the last train still moving. Over many rounds, a single coat might pass through six owners, stitched with their names. Your goal shifts from surviving to deciding what you leave behind.

**Ambience:** Photoreal 3D of rust, ballast, sodium floodlights and snow kicked up off the rails. The soundtrack is built from the train itself: wheel rhythm, brake hiss, and coupling slams layered into a driving percussive score that swells with speed. The mood is a sprint where every beat counts.

**Biggest risk:** Rhythm timing could fight with strategic thinking and leave players overwhelmed. To test it cheaply, paper-prototype the planning phase and pair it with a metronome-tapping execution phase, then compare the fun against a version with no beat.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P07

#### Brine Ledger

**Logline:** A salt-pan farming game in which the brine you evaporate crystallizes into the memories of a drowned village, and every harvest forces you to choose between understanding the dead and paying your rent.

**Core loop:**
- **Flood and seal:** Check the tide table, open sluice gates to let seawater into shallow clay ponds, then seal them and rake the brine to control how fast it evaporates in sun and wind.
- **Grow crystals:** Slow evaporation produces large, clear crystals, each holding one intact memory. Fast evaporation produces fine salt holding only fragments, but three times the volume.
- **Read or sell:** Hold a crystal to the light to replay a memory and pin it to a timeline board in your shed. Or grind it and sell it to the market cook, whose dishes make diners briefly recall things they never lived.
- **Walk the flats:** At spring low tide, cross the mudflats to the exposed roofs of the old village and use clues from the memories to recover objects before the water returns.
- **Repair:** Spend earnings on clay, gates and rakes before the autumn storms breach your ponds.

**Story & setting:** You inherit your aunt's salt works on an estuary that swallowed the valley village of Hollin forty years ago, when an upstream dam failed. Nobody in town talks about who was blamed. The memories surface out of order: a wedding, a shouted argument at the dam office, a child counting steps to a cellar. In one scene, a slow-dried crystal shows a woman pressing a brass key under the third stair of a blue-doored house. That night you check the almanac, wait for the lowest tide of the month, and wade out with a lantern to a chimney rising from the mud, counting stairs by touch as the water starts to come back in. Meanwhile, the cook is paying double for Hollin salt, and someone in town is buying all of it.

**Ambience:** Flat grey light, white crust cracking underfoot, the scrape of a wooden rake. The sound is mostly wind and gulls, plus a low choral hum when you hold a crystal to the sun. The mood is patient, damp and lonely, with dread rising each time the tide turns.

**Biggest risk:** Waiting on evaporation could feel like idle time instead of tension. To test it cheaply, build a paper prototype with dice for weather and a timer for tides, and see whether players agonize over sealing a pond early for money or holding out for a clear memory.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P08

#### Nine Sticks of Incense

**Logline:** You are a mountain war-spirit summoned into Joseon generals during the 1592 invasion, and every battle lasts exactly as long as the incense burning at their shrine.

**Core loop:**
- **Plan at the shrine table:** Push carved regiment tokens across an ink map of the peninsula. Then choose how many incense sticks to spend on this battle. The campaign has nine sticks per season.
- **Light and descend:** Possess a general and carve through hundreds of soldiers. Ash drops from a stick burning in the corner of the screen. That stick is your only clock, and nothing pauses it.
- **Command mid-combo:** Slam war banners into the ground to issue orders: hold the ford, fire the arrows, release the turtle ships. Each order burns seconds of incense, so every command competes with killing.
- **Ash out, return:** When the stick dies, you are pulled back to the shrine and the rest of the battle plays out from where you left the lines. Fewer sticks spent means more sticks left for later sieges.
- **Beat history:** Each campaign shows a par time taken from the historical record, such as "Busan to Pyongyang: 19 days." Retake ground faster than history did to earn ranks, unlock generals, and hold back later invasion waves.

**Story & setting:** The invasion of Korea in 1592 is drawn from the real campaign and fictionalized where the record is thin. Desperate villagers light incense to a forgotten tiger-spirit of Baekdu Mountain. You answer the call by borrowing the bodies of real-feeling commanders: a river admiral, a monk-militia leader, a disgraced border general. Each host has a different moveset. You cannot stay with any of them for long.

**Ambience:** The screen is painted in hanji-paper browns and pine greens, with dokkaebi fire flickering over muddy rice fields. A janggu drum pounds faster as the incense shortens, then cuts to silence when the ash falls. The mood is frantic: there is never enough time and always another valley burning.

**Biggest risk:** Spending seconds on orders may feel like a tax that punishes the fun of fighting rather than a sharp choice. To test it cheaply, build one graybox battle with a 3-minute timer, give orders a 2-, 5-, or 8-second cost, and watch whether playtesters plant banners willingly or avoid them.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P09

#### The Sluice Regent

**Logline:** You wake in the dark beneath a besieged capital wearing the empress's signet and no memory, and must rule her exiled court from the sewers while choosing which of her contradictory pasts to become.

**Core loop:**
- **Feel your way** through tunnels in text. You navigate by echo, current and smell, typing or choosing verbs: *listen at pipe, follow the draft, wade, close valve*.
- **Hold court** in flooded cisterns. Courtiers petition you, and each one remembers a different empress: merciful, cruel, foreign-born, a pretender.
- **Adopt a memory.** Accepting a courtier's version of your past rewrites your character sheet. "The Butcher of Velm" gives you intimidation and the old guard's loyalty. "The Scholar" lets you read the valve-ciphers. You can't hold incompatible selves.
- **Issue decrees through the plumbing.** Sluices, gas vents and grates are simulated systems. Flooding a tunnel drowns the usurper's patrol, and also the poor quarter that drains into it.
- **Live with it.** Decrees ripple upward as sounds, rumors and refugees arriving below. Those reports confirm or crack the identity you've chosen.

**Story & setting:** The imperial city of Orrent fell in a night. Its court survived by fleeing into the vaulted drains its emperors built and forgot. Down here, rank is measured by dry ground. You are carried in as the empress, but a servant swears you were the empress's double, and the double was condemned to these tunnels years ago. Every system you master tells you something about who built it, and who you were when you ordered it built.

**Ambience:** The game has no images, only spare second-person prose that gets shorter as the water rises and your lantern fails. Typography carries sound: whispers through pipes arrive fragmented across lines, and dripping gets its own rhythm in the margins. The mood is that of a confession being written by someone unsure whose sins they're confessing.

**Biggest risk:** A text interface could make systemic play feel like guessing the parser's vocabulary instead of improvising. To test it cheaply, build one Twine junction with three sluices and two petitioners, and watch whether playtesters invent a plan before reading the verb list.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P10

#### Four Who Followed Anna

**Logline:** In 1631, during the Thirty Years' War, a gunsmith, a widow, a deserter and a boy chase the mercenary company that took Anna. You fight in first person as each of them and freeze the battle to aim the other three.

**Core loop:**
- Fight in first person as one of four heroes, each with a fixed kit: Father (matchlock, 8-second reload), Aunt Grete (sling and poultices), Jörg the deserter (pike charge), and little Matthis (smoke pots, crawls through gaps). Swap between them instantly.
- Press **Held Breath** to pause. While paused, queue orders for the other three: "Grete, sling the drummer. Jörg, brace the doorway." Each pause dims the color a little, and it only returns after your next kill. Planning costs you the warmth of the scene.
- Pick up traces of Anna along the route, such as her ribbon or a carved spoon. Each trace charges one hero's ultimate with a memory of her. Father's ultimate is "Steady Hands": every queued shot lands true.
- At night in camp, treat wounds and choose who keeps watch. Wounds stay with a hero across missions, and a fallen hero is gone for good. Their ultimate passes to whoever carries their keepsake.

**Story & setting:** Swedish and Imperial armies are burning the Elbe valley. Anna was taken as camp labor by a Croat company heading for the siege of Magdeburg. The four follow her through plundered villages, frozen fords, and a baggage train you raid by moonlight. At Magdeburg they reach her during the sack. Anna has survived by making her own bargains. She will leave with them only if one of the four stays behind to hold the gate. The player chooses who stays.

**Ambience:** Woodcut-toned landscapes, with smoke hanging low over fields of stubble. Matchlock fire is sparse and loud, with long silences between shots, and a lone viol plays at camp. The mood is grief that keeps walking forward.

**Biggest risk:** Pausing could break shooter flow and make the game feel like a menu. To test it cheaply, greybox one farmyard fight and compare a version with unlimited pauses against one capped at three, then see which one players replay voluntarily.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P11

#### The Fog Peal

**Logline:** As the new bell-ringer of a mountain valley buried in permanent fog, you guide, warn and summon its people by composing and ringing permutations of bells. Each household answers only to its own sequence.

**Core loop:**
- **Read:** Paper slips drop down a chute from the tower base. They carry requests like "Midwife to Harrow farm," "Ewes loose on the east scree," or "Wolves heard near the mill."
- **Compose:** Build a path of rows from *rounds* (bells in order, 1-2-3-4-5-6) to a household's call, such as 3-1-4-2-6-5. In real change-ringing, a bell may only swap with its neighbor each row. Shorter paths reach the valley faster.
- **Ring:** Pull the ropes in rhythm. A late pull causes a *clash*: two bells strike together and the message blurs. A mangled call might send the blacksmith instead of the midwife.
- **Listen:** You never see the valley. Outcomes return as sound: a door, a dog barking, a handbell answering from a hillside, hooves on the bridge, or silence.
- **Learn:** Master named methods that unlock longer, faster sequences. Cast a seventh bell. Rewrite the call register as families marry, feud or leave.

**Story & setting:** Your master, the old ringer, died in the autumn. The valley people have not seen each other's faces in a generation, so they trust the tower to speak for them. Through the slips and the answering bells, you learn who is courting whom, who owes whom, and whose calls have quietly been removed from the register. One winter night, three slips arrive at once. Then a handbell rings from the high pass, sounding a call that isn't in the book. You have to decide whether to guide the stranger down.

**Ambience:** You stay in a single cramped ringing chamber: striped wool rope grips, a lantern, the register on a lectern, and a window of flat grey. The bronze bells hum with overtones, and the fog muffles every sound from below until it feels intimate. The mood is lonely responsibility, like being a switchboard operator for an entire community.

**Biggest risk:** The neighbor-swap rule could feel like math homework, and audio-only feedback could leave players lost rather than tense. To test both cheaply, build a four-bell paper or phone prototype. Give testers a sixty-second timer to reach a target call, then play recorded outcome sounds, and watch whether they lean in or reach for a pencil.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P12

#### The Paymaster's Blade

**Logline:** In 1632 Germany, a lone agent carrying a war chest slips behind Imperial lines and fights through mercenary armies, buying, threatening or slaughtering whole companies. Every coin and every corpse lands in a ledger that someone will have to answer for.

**Core loop:**
- **Infiltrate** an occupied valley at night. Scout camps, read company banners, and learn each captain's debts, grudges and arrears of pay.
- **Ignite** a battle on your terms: a mutiny, a burned powder store, a raid on a supply wagon. Then cut through hundreds of pikemen and arquebusiers in musou-scale combat.
- **Parley mid-fight:** reach a captain's banner and the battle slows into a tense exchange. Offer silver, reveal his general's betrayal, or threaten his men. His whole company may turn and fight beside you in the same clash.
- **Pay the bill:** turned companies demand wages. You can only fund them by plundering villages, ransoming prisoners, or letting your new allies "forage."
- **Answer the ledger:** after each mission, villagers, widows and deserters you affected testify at a campfire. Their accounts change which captains will trust you next.

**Story & setting:** You are Agnes Weller, a Swedish crown agent and former camp-follower who knows how mercenary armies really run: on unpaid wages. You are sent into Imperial-held Franconia to dissolve an army from within before it reaches Magdeburg's survivors. But each company you turn leaves its old employer's reprisals falling on the towns that fed it. You win the war by spreading it.

**Ambience:** The palette is mud brown, gunsmoke grey and the occasional scarlet sash. Matchlocks crackle, drums beat out of time, and there are long silences during parley where you hear only breathing and distant church bells. Victories feel like debts coming due.

**Biggest risk:** Stopping the combat for parleys could kill the musou rush. To test this cheaply, build one greybox battle with three captains and compare timed 15-second parleys against full pauses to see which keeps players aggressive.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P13

#### Ninety Seconds at the Sun Gate

**Logline:** Lumen, the last champion, holds the shattered gate of a besieged capital alone; you are her only surgeon, and between waves you get ninety seconds to put her back together.

**Core loop:**
- **Watch:** The battle plays out in the background as a wide, auto-run spectacle. Lumen cleaves through thousands of the Ashen Host while you scan her vitals bar and armor damage from the gatehouse window.
- **Call her in:** You choose when to ring the retreat bell. Ring it too early and the Host gains ground on the wall. Ring it too late and she staggers in bleeding out.
- **Operate:** Each wound is its own fast minigame. You trace a stitch along a slash, rhythm-tap to reset a dislocated shoulder, pull arrowheads with a steady drag, and balance tinctures on a scale.
- **Purge:** Cursed wounds open a zoomed-in view where tiny shadow-mites swarm the tissue. You flick them away with sun-salve before they spread, so a second horde fight plays out inside her body.
- **Choose:** When the timer ends she returns to battle. Your patch quality sets her strength in the next wave, and every shortcut you took leaves a scar with a lasting cost.

**Story & setting:** Aurelis is a city of white towers, besieged for forty days by the Ashen Host, an army raised from despair. Its defenders are dead or fled except Lumen, a sun-blessed knight who cannot fall while the city's light holds. Your character is Pell, a former apprentice barber with shaky hands. Over the campaign Pell learns that the Host's curse feeds on hopelessness. Lumen says little to Pell, but what she says shows whether Pell's healing is restoring her will or just her body. That decides whether good holds the gate or Lumen turns into the Host's champion.

**Ambience:** Saturated anime color: gold banners, cel-shaded armies spilling across a whole valley, and bright healing flares against the purple-black Host. A full choir and brass score swells during battle. In the gatehouse the music cuts to a ticking clock, Lumen's breathing and the scratch of the needle.

**Biggest risk:** Watching the battle you don't control could feel passive, which would make the minigames feel like interruptions instead of the core. To test cheaply, prototype just the bell-timing decision plus two surgery minigames in grey boxes, then check whether players lean in during the battle phases.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P14

#### Afterglow Below

**Logline:** A burned-out coat-check clerk falls through a nightclub's floor drain into a fungal underworld whose creatures throw slow, glowing parties, and she becomes the one who digs the tunnels that let the light reach every guest.

**Core loop:**
- **Look:** Each level is a side-on cross-section of soil. Click creatures in their burrows to hear what they're missing: warmth, a beat, a view of the dance floor.
- **Dig:** Click and drag to carve tunnels through soft loam. Roots, water pockets and sleeping beetles shape where you can and can't cut.
- **Route:** Place glow-spores, echo-shells and root-conduits so light and bass travel through your tunnels to every burrow. Classic point & click item use, but the "lock" is a creature's comfort.
- **Party:** When every guest is reached, the layer lights up in a slow rave. Watch it, wander it, chat with the guests. The bassline loosens the floor and opens the layer below.
- There is no timer and no fail state. A bad tunnel can be refilled with one click.

**Story & setting:** Mara worked coat check at a city club for six years and never once danced. One closing night she drops a ticket down a floor drain, reaches after it, and slides into the Underhum, a world of mole-folk, lantern-moths and mushroom elders. They hold one party per night, deeper each time, and every guest must be able to see it. Their old tunneller retired. Mara takes the shovel, collecting a lost item from each party (a glove, a scarf, a single earring) until the coat check of her old life slowly fills with things worth returning for.

**Ambience:** Dark earth cut by magenta, cyan and acid-green bioluminescence that pulses gently in time. The music is downtempo house heard through soil: muffled kicks, warm sub-bass, crickets on the hi-hat. It feels like the last hour of a party, when everyone is kind and nobody is leaving.

**Biggest risk:** Digging plus routing could feel like fiddly plumbing rather than calm play. To test it cheaply, build one paper-and-transparency layer, time how long playtesters take to route light to five burrows, and note where they sigh.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P15

#### The Ledger of Mercies

**Logline:** As the last regent of a starving empire, you swap words on a grid of courtiers' demands and bargain with factions over which ones you will match, knowing every decree you complete takes something away.

**Core loop:**
- The board is a 7×7 grid of words in plain type, such as GRAIN, STEEL, SILENCE, PRAYER and BLOOD. Each word is a demand pressed by a court faction.
- Before each turn, envoys whisper offers in text, for example: *"Match SILENCE twice and the Ministry will purge BLOOD from the eastern column."* You accept or refuse.
- You swap adjacent words. Three in a row grants that demand, and the game prints a decree in prose: *"The mills of Varn are given to the army. Varn will not eat this winter."*
- Cascades chain into longer decrees. They score higher, but each one drains more of the empire.
- If you break a sworn bargain, those tiles turn to CHAINED words that can't be swapped. They stay until you make amends with another deal.

**Story & setting:** The Hollow Throne rules a continent that is already dead. The rivers are poisoned, the provinces are silent, and the capital lives on a ledger of what remains. You don't win. You decide who suffers next and how long the court holds together. Each session is a "season," and it ends when a faction's resentment fills its margin. The final screen is a single printed page listing everything your decrees cost.

**Ambience:** The game is black text on yellowed paper with no illustrations. Every tile, envoy and consequence is a word or sentence you picture for yourself. The only sounds are a quill scratch on a swap, a dull seal-stamp on a match, and long silences between seasons. The mood is the exhaustion of signing papers you know are wrong.

**Biggest risk:** Words are slower to scan than colors, so matching may feel sluggish instead of tense. To test this cheaply, play a paper prototype with index-card words against the same grid in colored cards, and time how quickly players spot matches in each.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P16

#### Plain Hunt

**Logline:** As the lone bell-ringer of a drowned fenland parish, you guide boats through the fog by ringing mathematical bell patterns. Their echoes come back off the marsh and tell you where everyone is.

**Core loop:**
- **Pull** six bell ropes in rhythm, alternating handstroke and backstroke. Each pull must land on the beat or the bell rings late and the row smears.
- **Call** changes mid-ring ("Bob!", "Single!") to swap bells' positions. You build permutations, and a ringing is only "true" if no row repeats.
- **Listen** for echoes returning from the fog. Each bell's echo comes back from whatever it struck: reeds, water, a hull. Delay and pitch shift reveal distance and direction.
- **Steer** lost boats. Each family's boat follows its own bell, rowing toward where that bell sits in the row. A bell moving from lead to back pulls its boat from the east channel to the west.
- **Repair** between nights: re-hang cracked bells, splice ropes, and decide which family's bell to recast when you can only afford one.

**Story & setting:** In 1740 a sea wall fails and the parish of Saltmere floods for good. The surviving villagers live on punts and stilt-huts and move through a maze of channels that shifts with every tide. The church tower is the only fixed point left. Each of its six bells was paid for by a family and carries their name. You inherited the ropes from your mother, who vanished in the fog. Over one winter you learn that something else in the marsh rings back, out of time, in a pattern no ringer would call. Following it means ringing false rows on purpose, which costs the village its guidance for that night.

**Ambience:** The view is first-person in the ringing chamber: candle smoke, rope sallies in red and white wool, a window showing only grey. The sound is mixed in true positional audio, so the game is meant to be played with headphones and eyes half-closed. The mood is cold, patient work, with occasional dread.

**Biggest risk:** Permutation logic plus rhythm timing may overload players, making it feel like doing arithmetic while drumming. **Test:** run a paper prototype with four bells, using playing cards for rows, a metronome, and a friend reading out "echo" positions on a hand-drawn map, and see whether players start steering boats by ear within twenty minutes.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P17

#### Patience of the Empty Hand

**Logline:** A broke pulp writer inherits her grandmother's crumbling hillside estate and pays the bills by writing serialized kung-fu duels, each fight composed as a hand of solitaire, while her grandmother's journals suggest the house was won by cheating.

**Core loop:**
- **Draw a duel:** Each chapter is a solitaire layout. Your hero's techniques are cards in four stance-suits (Crane, Tiger, Snake, Willow). The opponent's attacks turn up from the stock.
- **Compose the fight:** Build descending runs that alternate stance families. A legal run reads as a flowing combo, and the game prints it as prose: *"She yields like willow, then the crane's beak finds his wrist."* A blocked tableau means your hero stumbles on the page.
- **Choose the ending:** Clear all four foundations for a clean victory, or end early on a "dirty" move, a hidden wildcard such as a feint, sand in the eyes, or a bribe. Dirty wins pay more, because readers love them.
- **Mail the chapter:** Your editor's letter answers with money, reader mail, and requests ("More villainy! Make the Ashworths pay!").
- **Wander the estate:** Spend your earnings on rooms and paths. Exploring unlocks new technique cards and new journal pages.

**Story & setting:** It is summer at Marrow Hill: orchards gone wild, a dry fountain, an old gardener who still practices forms at dawn. Your serial is thinly fictionalized local history. The neighbouring Ashworth family claims your grandmother stole the deed in a rigged duel in 1931. Every chapter forces a choice: whom you cast as the villain, which journal truths you print, and whether to let your fictional grandmother cheat. Villagers read the serial, and their opinions shift who visits, who sues, and who teaches you.

**Ambience:** The game is text only, presented as typewriter pages, letters, and journal scraps. Your solitaire moves are rendered as sentences you can reread as finished fiction. The tone is breezy and sunlit, with barefoot exploration and stone fruit, and a quiet unease under it.

**Biggest risk:** The generated prose could feel repetitive and break the link between cards and storytelling. To test this cheaply, hand-write 40 move-sentences, playtest a paper deck while reading the sentences aloud, and ask testers to retell their fight afterward.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P18

#### Hellbox

**Logline:** As the night typesetter of a censored newspaper, you hand-set headlines from a dwindling case of metal letters and smuggle real news past a censor who strikes out forbidden words.

**Core loop:**
- **Gather:** At dusk, collect tips from visitors at the shop door: a dockworker, a widow, a police clerk. Each gives a fact the city needs, such as "the strike starts at Pier 9 at dawn."
- **Compose:** Drag individual lead letters from your type case into a composing stick. Your letters are finite, so a story full of S's might leave you unable to set tomorrow's obituaries.
- **Pass the censor:** The censor reads your proof against a growing blacklist and stamps out offending words. A gutted line can flip its meaning. "Strike" won't survive, but "Heavy calm expected at Pier Nine; all hands rest" might.
- **Print & read the city:** Crank the press. The next day, a map of the city shows who understood your message: crowds gather, shops close, or nothing happens.
- **Recast:** Melt worn or confiscated type in the hellbox to cast new letters. Melting costs time and attention from neighbors, and it risks a raid.

**Story & setting:** Portevel, an invented coastal republic in 1931, is three months into emergency rule. The paper's owner fled and left you the keys. Readers slowly learn your codes, and so does the censor. The censor is a tired former schoolteacher who sometimes pretends not to see things. Over forty nights, the city's mood shifts toward a general strike or toward collapse, depending on what people understood and when.

**Ambience:** The shop is lit by one hanging bulb and the orange glow of the melting pot, with ink-black shadows. You hear rain, lead clicking into the stick, the press thumping like a heartbeat, and occasional boots on the cobbles outside. The mood is quiet and slow, and each sentence you set feels risky.

**Biggest risk:** Judging open-ended wordplay could feel arbitrary, leaving players unsure why readers did or didn't understand a message. To test it cheaply, run a paper prototype with letter tiles, a friend playing the censor with a written blacklist, and a third player who only sees the censored result and must guess the hidden fact.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P19

#### Thirteen Bones Down

**Logline:** You are a squishy alien spelunker whose body is a mahjong hand, and every tile you draw or discard reshapes your limbs as you descend into the hollow core of a living planet.

**Core loop:**
- **Draw** a tile from the dungeon wall each step. The tile grafts onto your body: bamboo becomes a leg, circles become eyes, characters become a voice that can bargain.
- **Discard** one tile to stay at thirteen. It drops onto the floor behind you, and the dungeon can **claim** discards the way an opponent calls *pon*. Three matching discards fuse into a monster built from your old parts.
- **Meld** sets to lock in a body plan. A pung of East Winds gives you gills for flooded caverns, and a run of 4-5-6 circles gives you a periscope eye that reveals traps.
- **Declare** a winning hand to tear open an exit and bank your loot. You can also push deeper with a nearly finished hand ("tenpai") for richer floors, at the risk of the wall running dry.
- Between dives, **sculpt** your starting body at camp by choosing which honor tiles you begin with and which suits your species favors.

**Story & setting:** Kesh-Ombu is a planet-sized organism that sleeps in a slow orbit. Its interior is a maze of chambers that shift when it breathes. You belong to the Vell, a jelly folk who can wear any shape, and you go down to harvest "bones," the luminous tiles the planet grows. Rival Vell crews mutter that the planet is waking up, and each layer deeper feels more awake.

**Ambience:** Huge cathedral-sized ribcages glow teal and coral, and your wobbly hero is a tiny speck framed against them. The soundtrack is breathy marimba over a distant heartbeat that speeds up as the wall shrinks. The tone is comic peril: your character literally falls apart, and that is funny right up until it isn't.

**Biggest risk:** Players who don't know mahjong may not see why a hand is close to winning, so the tension never lands. To test it cheaply, run a paper prototype with a real tile set and body-part stickers on ten non-mahjong players, and measure whether they can predict their next useful draw by the third dive.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P20

#### Scaffold
**Logline:** A physics platformer in which you climb a flooded cathedral by building scaffolding beneath yourself and taking it down behind you.

**Core loop:**
- Carry poles, clamps, and boards on your back. Weight affects your jumps.
- Build platforms that hold or sway depending on how you brace them.
- Reach damaged carvings and repair them, which unlocks lifts and stairwells.
- Take down scaffolding you no longer need to reuse its parts. Supplies are always short.
- The water rises with each spring tide, so lower levels become unusable.

**Story & setting:** A drowned future port city keeps one cathedral above water through stubbornness and donations. You are the last scaffolder, working with an elderly stonemason who directs you by radio. Some carvings show the city's past floods. The mason's last request is to repair the topmost angel.

**Ambience:** Teal floodwater, golden light shafts, and pigeons. The sounds are clanking poles, echoing creaks, and the mason's voice on radio. The mood is vertigo, care, and solitude.

**Biggest risk:** Building tools could slow platforming to a crawl. To test it, build one 2D level with three scaffold pieces and time how long players spend building versus moving.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P21

#### Palette Fever

**Logline:** A grey plague drains the color from a bright fantasy kingdom, and a young court cartographer and her party race to map the disease by playing the strange games it plants in each patient's mind.

**Core loop:**
- **Travel** a hand-painted world map where grey creeps outward from the capital each in-game day. Choose which town to save next and which to leave behind.
- **Diagnose** infected villagers by entering their "fever-games." A fisherman feels his tides as a rhythm game. A baker counts the world as a sliding-tile puzzle. Clearing a fever-game reveals a **Symptom Glyph**.
- **Battle** the Pallors, grey spirits that leak out of cured patients, in turn-based JRPG combat. Glyphs equip as skills, so studying one illness gives you the weapon against the next.
- **Compose** cure drafts on a glyph grid at your field lab. Each failed draft shows which symptoms it misses, which points you toward unexplored towns.
- **Return** to restored towns, where recovered patients teach your party their fever-game as a permanent ability. Cures become new tools for exploring.

**Story & setting:** Halcyra runs on color. Rivers sort themselves by hue, and dragons molt stained glass. When the Fever begins, the royal healers find no single cause. Every patient carries a fragment of a pattern. Orrin, a cartographer's apprentice who sees maps where others see symptoms, recruits a lute-playing moth knight, a retired spice-witch, and a sulky golem who has never been sick. The final mystery is that the Fever is a forgotten god trying to communicate, and the cure is learning its language before it erases everyone who could.

**Ambience:** Saturated gouache palettes. Grey areas are drawn as unfinished pencil sketches that fill back in with watercolor bleeds when cured. The soundtrack loses instruments in infected towns and regains them, layer by layer, as you heal people. Every new fever-game should feel like opening a stranger's diary.

**Biggest risk:** Too many unrelated minigames could feel like a disjointed collection rather than a single game. To test cheaply, paper-prototype five fever-games with a shared glyph-combining rule and see whether players chase the cure grid or just skip the games.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P22

#### Lent
**Logline:** A management sim about running the only lending library in a town without power, where every loan changes what people know.

**Core loop:**
- Each morning, borrowers arrive asking for things like "something about fixing pumps" or "a book my daughter will like."
- Recommend titles from your physical shelves, which are limited, damaged, and sometimes duplicated.
- Track overdue books by visiting borrowers' homes. You learn about their lives and sometimes find books ruined or annotated.
- Decide what to copy by hand, which is slow and uses up rare paper, and what to trade away to neighbouring towns.
- Over time, the town's skills, quarrels, and politics shift based on what it has read.

**Story & setting:** Eleven years after the grid failed, a canal town is rebuilding. The mayor wants the engineering manuals kept under lock and key. A preacher wants certain novels burned. A teenager keeps borrowing chemistry books, and you don't know why.

**Ambience:** Candlelit stacks and paper rendered in a dry-brush style. The sounds are page turns, rain on skylights, and a date-stamp that thunks with every loan. The mood is quiet responsibility.

**Biggest risk:** The consequences may be too delayed for players to feel their choices. To test it, run a tabletop session with one game master and twenty book cards, and check whether players can trace a town event back to a specific loan.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P23

#### Thimbleworth Owes You

**Logline:** An exiled dormouse returns to a village of tea-sipping woodland creatures and trades jam, gossip and promises until the five councillors who flooded her burrow vote, one by one, for their own ruin.

**Core loop:**
- **Read** the morning post: letters, council notices and overheard chatter, written in gentle storybook prose that hides threats and opportunities.
- **Trade** in the market square: swap your goods (bramble jam, knitted scarves, secrets) for favours, written as IOUs in your Ledger. Each favour has a weight and an expiry.
- **Call in** favours before the weekly council vote. Spend them to sway the swing creatures (the nervous vole, the bribable badger) toward motions you quietly drafted.
- **Watch** the vote happen as a short scene. A passed motion moves one councillor closer to disgrace: a shop license revoked, a cousin deported, a scandal made public.
- **Settle debts.** Anyone you owe can call in a favour at the worst moment, and they will.

**Story & setting:** Thimbleworth is a hedgerow village of thatched teapot houses run by a council of five. Last spring they voted to "relocate" the lower meadow to build the Mayor's pond. Your family did not get out in time. Now you return as Mrs. Bramble, a sweet widow with a jam stall and a very good memory. The game ends when all five are ruined, or when your own Ledger of debts is exposed and the village turns its kindness on you.

**Ambience:** The game is text only, set in cream-coloured pages with hand-lettered chapter headings. The narrator's voice is a lullaby: "Councillor Pip wept so prettily when they took his acorns. You brought him a scone." The sound is soft rain, a ticking clock, and the scratch of a quill whenever a debt is written.

**Biggest risk:** Trading favours could turn into dry spreadsheet work that drowns out the dark storybook tone. To test cheaply, run a paper prototype with IOU index cards and one narrated council vote, and see whether players talk about the villagers or about the numbers.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P24

#### Plain Hunt

**Logline:** You conduct six exhausted bell-ringers in the last standing church tower of a flooded fen parish, composing change-ringing sequences that steer fog-blind boats home by sound alone.

**Core loop:**
- **Listen:** boats sound horns from the fog. Pinpoint each one on a chalk tide-chart by pitch, direction and echo off drowned rooftops.
- **Compose:** build the next rows of ringing using change-ringing's single rule: only adjacent bells may swap places. Shift a bell's position in the row so it strikes at a moment pilots read as "bear left," "shoal ahead" or "hold."
- **Conduct:** call the changes live, on the beat. Each ringer has stamina, sore hands and a temper. A late pull garbles the message, and a boat drifts toward the old railway embankment.
- **Tend:** by day, rest the band, splice frayed ropes, ration food and trade with arriving boats. Newcomers bring pilots who learned different signal dialects, so you have to rework your patterns.
- **Learn methods:** unlock longer ringing patterns that carry more information but drain the band faster.

**Story & setting:** A sea breach has drowned an English fen parish. The church sits on the only high ground, and the surviving villagers live on boats among submerged hedgerows. Every night of fog season, your band climbs the tower and rings. Conversation happens between pulls: Agnes, a retired postmistress, refuses to rest even with bleeding palms, and young Tom keeps rushing his stroke. You can't see the boats, only hear whether they answer. Chalk tallies on the wall record who came home. The final night asks whether to spend the band's last strength guiding a single straggler, or to ring a muffled peal for everyone the water took.

**Ambience:** One oil lamp, red-and-white striped rope grips rising and falling, and outside the louvers nothing but grey. The sound carries most of the game: bells overlapping and decaying, ringers breathing hard, distant horns, water slapping stone. The mood is tired, communal and stubborn.

**Biggest risk:** The permutation puzzles could feel like abstract math disconnected from the boats, so ringing becomes a spreadsheet instead of a rescue. **Cheap test:** in a room, six people swap numbered cards under the adjacent-only rule while a blindfolded "pilot" moves a token across a grid based on the order of claps. See whether both sides feel the link.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P25

#### Crustose
**Logline:** A territory strategy game played as a lichen colony spreading across a gravestone over 400 years.

**Core loop:**
- Spread across a stone surface mapped at the micrometre scale, choosing between fungal partners for reach and algal partners for energy.
- Survive droughts, frosts, and acid-rain decades by going dormant at the right time.
- Negotiate borders with rival lichens. Grow over them, form a truce line, or fuse with them.
- The human world passes in time-lapse: mourners, moss scrubbers, a war, a church closing. Each era changes the light, moisture, and pollution you live with.

**Story & setting:** The stone belongs to a girl named Agnes Pell (1781–1789). The inscription you slowly cover, and the visitors who come and then stop coming, tell her family's story in fragments. Near the end, a conservator arrives with a brush, and you have to decide whether to leave her name readable.

**Ambience:** Macro photography textures, with sunlight sweeping across the stone in seconds. Generations of human life are compressed into a drone of choral voices. Wet seasons feel abundant, and the drone gets brighter.

**Biggest risk:** Growth this slow may give the player too few decisions. To test it, build a grid-based Game of Life variant with two partner types, and measure decisions per minute against player interest.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P26

#### Thirteen Orphans at the Gate

**Logline:** A lone swordswoman holds a mountain pass against an endless horde, and every Mahjong tile she throws away walks back toward her as an enemy.

**Core loop:**
- **Draw and discard:** Each turn you draw a tile and discard one. Discards don't sit in a pond. They spawn on a lane facing you as enemies, scaled to the tile's value.
- **Build a hand to strike:** A completed hand unleashes a sword technique. Its yaku sets the shape of the attack: All Pungs cleaves one lane, Pure Straight sweeps a row. Its han sets the damage.
- **Riichi as a vow:** Declaring riichi locks your hand. Your discards are now forced, so the horde grows with nothing you can do about it, and the payout doubles.
- **Wounds cost hand slots:** Enemies that reach you tear a tile from your hand, and your maximum hand size shrinks for the rest of the night. You can see it as bandages and a broken sleeve on your fighter.
- **Customize between waves:** At the campfire, you ink yaku onto your fighter as tattoos and fit gear that bends the rules. A red hairpin makes one suit's 5s count as dora. A cracked mask lets you call pon off your own discards before they march.

**Story & setting:** Rin is the last of thirteen guardians sworn to the Orphan Gate. The other twelve are dead. Dawn is nine waves away, and the horde behind the pass is made of the village's own lost things: lanterns, dolls and festival masks that have turned hungry. She cannot win. She can only hold until the sun comes up. Each tattoo she takes is a technique one of the fallen guardians taught her, so her customized body becomes the memorial to them.

**Ambience:** The look is saturated cel-shaded anime: cherry-pink skies, glossy ivory tiles and speed-line attack cuts. That brightness sits against a fighter who is visibly falling apart over the run. The music is a taiko heartbeat that speeds up as the lanes fill, and it drops out completely whenever you declare riichi.

**Biggest risk:** Players who don't know Mahjong may not be able to read which discards are dangerous, so the horde feels random. **Cheap test:** Run a paper prototype with a real tile set and coins as enemies, then see whether non-players start holding back high-value tiles by the third wave.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P27

#### The Lantern Oath

**Logline:** In a fog-choked Victorian capital built over a sleeping dragon, you are a sworn carriage-racer whose midnight routes through the city's hex-wards decide which magistrates rise and which fall.

**Core loop:**
- **Petition:** Before each race night, ward magistrates offer passage rights, spirit-beast teams, and favors. Every favor you accept becomes a sworn obligation token.
- **Plot:** Draw your route across the hex-grid city. Each hex belongs to a faction. Crossing it grants momentum, shortcuts or shrine blessings, and its owner counts the crossing as an alliance or an insult.
- **Race:** Turn-based hex movement with momentum. Push a hex too far and your qilin team stumbles. You can ram rivals, which brings disgrace, or yield the line, which earns honor. Key turns cut to slow-motion cinematic shots.
- **Council:** Your finish order and route become votes. Spend reputation to pass ordinances that physically reshape the grid: raise a bridge, close a gate, extinguish a ward's lanterns. The next race runs on that new map.
- **Reckoning:** Unpaid obligations come due. A patron may order you to throw a race. Obey them or keep the racers' code.

**Story & setting:** Corvenhall is all spires, soot and gaslight. Its foundations rest on the coils of Lung-Mother, a dragon whose dreams hold the city up. By old charter, council seats go to whichever wards the night-racers favor. You are bound to a disgraced magistrate who saved your life. Rival racers serve the factions you must outmaneuver. As the dragon stirs, every route you choose tilts the city toward a coup, a reform, or collapse.

**Ambience:** Black-iron streets lit by red paper lanterns, with fox-spirit shrines tucked into Gothic alcoves and lacquered hansom cabs pulled by smoke-maned beasts. The score layers erhu and taiko over a cathedral organ. Rain hisses while council chambers go silent before a vote.

**Biggest risk:** Racing and politics could feel like two separate games stapled together. To test this cheaply, build a paper hex map with faction-colored tiles and debt tokens. Check whether players pick their routes for political reasons rather than speed alone.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P28

#### Armistice Ballroom

**Logline:** Grounded ace pilots of a frozen air war settle every grievance in one-on-one duels inside their own redesigned family manors, and each victory hands the loser's heir a reason to come back.

**Core loop:**
- **Scheme:** Between duels, host a gala. Spend favors on bribes, seating charts and leaked rumors to set the next duel's terms: weapons allowed, the referee's bias, which delegates watch.
- **Build:** Open the level editor and remodel your inherited estate into a fighting stage. Place collapsing balconies, hangar doors that open onto your parked fighter plane, and a gramophone that drops the chandelier on the chorus.
- **Fight:** Run a 2D duel on your stage or the rival's. Fighters wall-bounce off portraits, climb into cockpits for one strafing-run super, and duck under prop wash.
- **Inherit:** The loser's child takes over their line with a "grudge" move built from your best combo. The winner annexes one room of the losing manor into their own editor palette.

**Story & setting:** Two decades into a stalemated sky war, the Armistice bans flying for combat. The aviation dynasties now fight their war through televised "courtesy duels" held in their ancestral homes. You inherit a crumbling manor, your mother's aircraft, and her unfinished feud. Every family remembers who wronged whom. The campaign runs across five generations, and the final heir has to decide whether to break the cycle.

**Ambience:** The look is bright travel-poster art: chrome propellers, lacquered ballrooms and sunlit runways visible through tall windows. Each dynasty has an upbeat pop anthem with a chorus that triggers stage hazards. The cheerful music plays over duels that are polite, rigged and vicious.

**Biggest risk:** Players who build hazard-filled stages can make duels unfair and unreadable. To test this cheaply, paper-prototype five stage pieces and run playtests that cap hazards by a "decorum budget."

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P29

#### The Interpreter
**Logline:** A dialogue game in which you translate between two families arranging a marriage, and can bend what each one says.

**Core loop:**
- Hear a line in one family's language, shown as word-by-word glosses you learn over time.
- Choose a rendering: literal, softened, sharpened, or a fabrication.
- Watch reactions. Each family keeps its own memory of what was said.
- Get caught when a family member speaks the other language better than they claimed.
- Steer the result toward marriage, a breakdown, or something neither family expected.

**Story & setting:** Two descendant cultures share a generation ship but separated three centuries ago. The engineering decks and the agricultural decks now need an alliance, and you are the only fluent speaker of both languages. The bride and groom have met, and they each confide in you separately.

**Ambience:** Narrow corridors lined with grow-lamps on one side and pipework on the other. Each culture has its own percussion-based score, and the two merge when the families find common ground. The mood is tense, intimate, and sometimes funny.

**Biggest risk:** Learning invented languages may wear players out. To test it, prototype a 30-word vocabulary with glosses and see whether players feel clever after five conversations.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P30

#### Plain Hunt

**Logline:** As the last trained bell-ringer in a fog-bound alpine village, you guide lost travelers down the mountain at night by ringing permutation patterns that encode routes.

**Core loop:**
- At dusk, climb the tower and read the slate: which travelers are out, where they were last seen, and how thick the fog is.
- Choose a "method" from the half-burned method-book. Each method is a sequence of bell orderings that locals learned as a route, such as "Cambridge Minor: keep the stream on your right until the cairn."
- Ring it. You pull your own rope in rhythm and call changes to five villager ringers. A late pull or wrong call scrambles the sequence, and travelers act on what they actually heard.
- Watch lantern dots on the black slope below. Cliffs delay echoes and wind swallows the treble bell, so you switch methods mid-peal to correct a drifting traveler.
- By day, train ringers whose stamina and timing improve, recast a cracked bell, and reconstruct missing methods from fragments that rescued travelers bring you.

**Story & setting:** The valley of Hesk, in an 1890s mountain community without electricity. A fever killed the old ringing band, and you, the sexton's daughter, know barely enough to ring. Pilgrims, smugglers, and goat herders still cross the pass in fog season, and your brother went up three nights ago. As you rebuild the method-book, you find one method that leads travelers to a ravine. Someone used the bells to kill before, and that person is now on your band.

**Ambience:** Inside, the ringing chamber is lit by one oil lamp, with red-wooled rope grips and visible breath. The window shows only darkness and a few moving points of light. You hear real bell overtones, creaking ropes, and ringers counting under their breath, all muffled whenever the fog thickens. The mood is tired, focused vigilance with long silences.

**Biggest risk:** The permutations could feel like abstract math, and players may not be able to tell how their ringing caused a traveler's choice, which would make failures seem arbitrary. To test it cheaply, run a paper prototype: one player "rings" six tuned glasses from a method card while a blindfolded partner moves a token on a grid using route rules, then check whether both can trace each mistake back to its cause.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P31

#### Furrow
**Logline:** A precision driving game set at a competitive ploughing championship, where the goal is the straightest and most even furrow rather than speed.

**Core loop:**
- Walk your plot, set marker poles, and read the soil for slope, stones, and wet patches.
- Drive a vintage tractor at walking pace, making small steering corrections while watching a distant pole.
- Adjust plough depth and pitch between passes. Bad settings give you ragged furrows.
- Judges score straightness, crown, finish, and neatness at the headland.
- Restore tractors and ploughs between events.

**Story & setting:** The game follows a season of county ploughing matches in contemporary rural Ireland. You have inherited your late uncle's 1958 tractor and his rivals, including the neighbour he didn't speak to for thirty years. The rivals' commentary hints at why. The finale is the national match.

**Ambience:** Wet green fields, crows following the plough, and low clouds. The sound is the tractor's two-cylinder thump, turned earth, and radio commentary drifting from a marquee. The mood is stubborn and meditative.

**Biggest risk:** Players may hate driving slowly. To test it, build a top-down prototype with a single pole and a score for line deviation, and see whether players reach for "one more try."


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P32

#### The Hum Census
**Logline:** An acoustic detective game in which a city engineer triangulates a low hum that only some residents can hear.

**Core loop:**
- Place microphones on rooftops, in basements, and in drains. Each one records a spectrogram over a 24-hour cycle.
- Overlay the recordings to triangulate sources, filtering out traffic, HVAC systems, and trains by their frequency signatures.
- Interview the people who report the hum and plot their complaints by time and location.
- Rule out suspects such as substations, a fermentation plant, and an illegal server farm by getting them switched off at night.
- Watch for the moment the source stops behaving like a machine.

**Story & setting:** The game takes place in a near-future arcology that houses 400,000 people. Complaints rise each winter. You are the council's last acoustician, working from a van. Late in the game you find that the hum is made of residents' sleep-talk, carried through the building's shared ventilation and amplified into a single shared murmur.

**Ambience:** Fluorescent nights, concrete stairwells, and phosphor-green spectrogram screens. The sound design is the game: subwoofer-level drones under clean, close-miked footsteps. The mood is tired, patient, and faintly paranoid.

**Biggest risk:** Spectrogram reading may feel like homework. To test it, build a three-microphone web prototype using real field recordings and see whether players enjoy isolating a single fridge compressor in a recording of a flat.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P33

#### Sower
**Logline:** An aerial arcade game in which you drop seed bombs onto burned hills and watch ecosystems return over the seasons.

**Core loop:**
- Fly low over terrain while managing fuel and wind.
- Fire seed pods of different species, timing your drops for slope, soil, and shade.
- Return seasons later to see what grew, what failed, and what invaded.
- Balance succession by planting grasses first, then shrubs, then trees.
- Unlock wildlife as the habitat recovers.

**Story & setting:** In a near-future coastal range scarred by megafires, you are a contract pilot for a reforestation co-op. Locals have opinions about which species belong there. Ranchers want pasture, and an elderly botanist wants native oaks. Each flight is in effect a vote.

**Ambience:** The palette moves from black ash to fresh green, with golden morning light. The sounds are engine drone, wind noise, and birds that return over time. The mood is repair and hope.

**Biggest risk:** The delay before results may undercut the fun of flying. To test it, prototype one hill with time-lapse growth between runs and see whether players want to fly again.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P34

#### The Still Hand

**Logline:** A coroner who once froze on the battlefield solves murders along the 12th-century Silk Road by re-fighting each victim's final duel, move by move, in slowed and pausable 3D combat.

**Core loop:**
- **Examine** the body: each bruise, cut and broken bone is logged as a "wound glyph," the fingerprint of a specific strike.
- **Reenact** the death in a 3D arena built from the crime scene. You play the victim; a faceless reconstruction plays the killer. Pause at any moment to rotate the camera, read stances and queue up to three moves, then release time and watch them play out.
- **Match** the reenactment to the wound glyphs. When every wound lands where it did on the body, the faceless figure takes on a fighting school, a dominant hand and a height, and your suspect list narrows.
- **Confront** the suspect in a real duel. In this fight, pauses come from your breath meter, which refills only through calm, unbroken sequences. Panic wastes it.

**Story & setting:** Wen Shao was a Song dynasty soldier who dropped his spear mid-charge and has carried that shame into a magistrate's mortuary. Assigned to follow a caravan route, he investigates killings in a Kaifeng teahouse, a Samarkand caravanserai, a Persian walled garden and a Byzantine dye-works. The deaths are linked by a single impossible strike. Each confrontation makes Wen face a fighter his younger self would have run from.

**Ambience:** Painted-silk landscapes, with mist and lanterns that drift visibly when time slows. Strings and low brass swell with the tempo of a duel. Pausing holds a single sustained chord, like an inhaled breath, so stillness feels like part of the music rather than a menu.

**Biggest risk:** Pause-heavy fighting could feel like solving a puzzle with no physical tension. To test cheaply, build one greybox arena with one wound set and compare player engagement with unlimited pauses versus breath-limited pauses.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P35

#### Glean
**Logline:** A stealth game about gathering the grain left behind in a lord's fields, in the hours when gleaning is forbidden.

**Core loop:**
- Enter a reaped field at dusk. Stubble crunches underfoot and the bailiff's lantern patrols.
- Pick up fallen ears one at a time. Bending low hides you, but it is slow.
- Read the sky. Cloud cover darkens the field, while moonrise exposes you.
- Hand grain off to your children hiding in the hedgerows. They move on their own and sometimes panic.
- Back home, grind and ration the grain, and decide who eats this week.

**Story & setting:** The setting is an invented late-medieval valley where the old right to glean has been sold to a wool merchant. You are a mother of three, and your village is quietly starving. Other gleaners organise night raids, and a sympathetic reeve leaves gaps in his patrols. The fields get bigger and the guards more numerous as enclosure spreads.

**Ambience:** Indigo nights, pale stubble, and lanterns that throw long gold cones of light. The sound is all crickets, footsteps, and your own breath. The mood is hunger and tenderness.

**Biggest risk:** Grain-picking may be too repetitive for a stealth game. To test it, greybox one field with three guard patterns and count how often players make a meaningful route choice.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P36

#### Undertow
**Logline:** A route-planning roguelite in which you gather cockles on a tidal bay and must read the sand to get back before the sea returns.

**Core loop:**
- Check the day's tide table and weather, then choose a stretch of mudflat to work.
- Walk out, probing the sand with a rake to find cockle beds. Each probe costs time and fills your basket.
- Read surface clues as you go: ripples show firm ground, a glossy sheen means quicksand, and channels can quietly refill behind you.
- Head back when the tide turns. A heavy basket slows you, and you can drop it to save yourself.
- Sell the catch, repay the boat-hire debt, and buy upgrades such as a lantern, a better rake, or a cart.

**Story & setting:** In 1904 you are a widow on a northern English bay, gathering cockles to pay off your husband's debts. The bay rewrites itself every season, and the sands are dotted with the posts of people who misjudged them. An old sands-guide teaches you to read channels in exchange for a share of your catch. One evening he doesn't come back.

**Ambience:** The palette is flat grey-gold, with huge skies and a horizon you can barely see. The soundtrack is curlews, the suck of boots in mud, and the far-off hiss of the tide, which grows louder whether or not you notice it.

**Biggest risk:** The tide threat could feel like an arbitrary timer rather than something you can read and outsmart. To test it, build a paper prototype on a hex map where tide cards flood cells in hidden but deducible patterns, and see whether players can learn those patterns.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P37

#### Vigil
**Logline:** A real-time keepsake game in which you keep a candle burning in a window for a sailor over several weeks.

**Core loop:**
- Open the game once or twice a day, real time, to trim the wick, replace the candle, and clear frost from the glass.
- Read letters that arrive at irregular intervals, and reply in small handwritten notes.
- Exchange news with the town's other waiting families.
- Supplies cost money, which you earn by mending nets in short sessions.
- If the candle goes out, the town notices and talks.

**Story & setting:** In an 1880s whaling town, a young wife waits for a ship that is due back in six weeks. Letters drift in with the gossip of other ports. The ending depends on the weather and on whether you kept faith, though not in a way that directly decides whether the ship returns.

**Ambience:** A single room by a frosted window, with candlelight and night outside. The sounds are wind, the occasional church bell, and a clock. The mood is patient, lonely, and hopeful.

**Biggest risk:** Players may forget to return or resent the obligation. To test it, run a two-week prototype using text-message reminders and see how many people keep tending the candle.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P38

#### Plain Hunt

**Logline:** As the last bell-ringer on a fog-bound island, you guide fishing boats home by ringing change-ringing patterns from the church tower. Each pattern sends sound out in a different shape across the water.

**Core loop:**
- Fog rolls in. Listen for foghorns and radio scraps to estimate where each boat is drifting.
- Pick a method: a fixed sequence in which the bells swap order. Then open or shut the tower's louvres to aim each bell's pitch into the wind.
- Ring live. Pull the ropes in rhythm and shout "calls" mid-sequence to reorder the bells on the fly. Boats steer toward the spots where the overlapping tones converge.
- A clash, where two bells strike together, throws a false echo that can lure a boat onto the rocks. You hear the hull crack in real time.
- Between fogs, splice frayed ropes, decipher old peal boards to learn new methods, and recruit villagers as ringers. Each one has a tempo quirk: one rushes, one drags, one only rings sober.

**Story & setting:** Saint Ysolde's is a fictional North Atlantic island in 1953. Two winters ago, the entire ringing band drowned when their boat went down. You are Nell Pascoe, the vicar's widowed daughter, and the only person left who remembers how to ring. As the fogs thicken, a second set of bells begins answering yours from out on the water, ringing a method no peal board records. Following that sound pattern pulls you toward the reason the band put to sea that night. It also raises the question of whom they were trying to call home.

**Ambience:** The palette is grey-green, broken only by lantern light and wet slate. Sound is the main channel of information. The bells are mixed binaurally, foghorns pan across the stereo field, ropes creak, and your own breathing gets ragged on long touches. The mood is tired vigilance, the feeling of staying awake for other people.

**Biggest risk:** Change-ringing notation is opaque, so play could collapse into memorizing number tables instead of listening and steering. To test it cheaply, run a paper prototype: one player rings four handbells following printed cards while a blindfolded "boat" player walks a taped room using sound alone. If the boat reaches the harbor and both players argue happily about the calls, the core works.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P39

#### Rue & Thyme

**Logline:** On a quarantined 1918 island where paper is burned on sight, you plant flower corridors so trained bees can carry scent-messages between isolated families.

**Core loop:**
- **Take a request** at a cottage window: a mother on the south shore wants her son at the lighthouse to know she has a fever but isn't afraid.
- **Compose the message** by loading a hive with scent combinations from a vocabulary you expand over the game: thyme = "I am well," rue = "forgive me," smoke-wort = "stay away," and a mix of lavender and thyme reads "come quickly." Wrong ratios change the meaning.
- **Plant the route** across a hex-map of moor, cliffs and stone walls. Bees follow nectar, so you sow seedlings along their path. You have to account for prevailing wind, rain days and a feral hive that steals foragers.
- **Release and watch** the swarm fly in real time, scattering seeds or swatting rival bees when they drift. Then **read the reply** from the scent returned on their bodies.
- **Live with misreadings.** A garbled message can push a family to break quarantine, which spreads sickness and closes off parts of the map.

**Story & setting:** You are the island's beekeeper, and the only person who is immune, so the doctor's council lets you walk the roads. Over one autumn you carry confessions, wills, gossip and one secret engagement. You gradually learn that the council is using your hives to track who is sick, and you have to decide whether to corrupt their messages. The ending depends on which households you kept connected and which you let go silent.

**Ambience:** The palette is wet heather, slate and late-season gold, rendered in thick painterly strokes that blur when it rains. You hear constant wind, a hum that rises and falls with the hive's mood, and faint coughing from behind shuttered doors. The tone is quiet and grieving, with the warmth of intimate words passing through strangers' hands.

**Biggest risk:** The scent vocabulary could feel like arbitrary symbol-matching, and route planting could turn into fiddly busywork that keeps players away from the human stories. To test it cheaply, run a paper prototype with flower cards on a printed hex map, a wind die and five handwritten requests, and see whether players care about a misread message or just optimize paths.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P40

#### Call Changes

**Logline:** As the tower captain of a fog-locked mountain parish, you guide shepherds, midwives and search parties through the valley by ringing coded permutations on eight church bells.

**Core loop:**
- **Read the day:** Read the slate of requests left at the tower door. A goatherd is missing above the quarry, a wedding needs announcing, and the smith wants the hour rung early.
- **Compose a touch:** Build a sequence of bell orders from change-ringing rules. Each bell may swap only with its neighbor per row. The bell that leads each row spells out a message in the valley's old ringing code.
- **Ring it:** Pull ropes in rhythm with your ringers, each a villager with their own timing and fatigue. Hold a bell up too long and it drags the row. Pull too hard and you crack the rhythm, or the bell.
- **Listen back:** Wait for replies from horns, dogs and distant handbells. Their direction and pitch tell you whether your message was understood. Then adjust your next touch on the fly.
- **Maintain the band:** Between nights, recruit and train ringers, re-hang bells, and trade with the valley for rope and grease.

**Story & setting:** Brennock sits in a valley where the fog never fully lifts, so sound has replaced sight. Over a long winter, the old captain's ledger reveals that some of the codes were changed decades ago. Certain sequences once lured travelers onto the scree. As you ring, you decide whether to keep the village's comfortable misreadings or teach it the true code and expose who rewrote it.

**Ambience:** The tower interior is lit by one lamp: sallies swaying, breath visible, and the counted rows chalked on the wall. Outside there is only gray and sound. Bells bloom and decay in stereo, and faint replies come from exact compass points. The mood is the tense patience of someone waiting for an answer in the dark.

**Biggest risk:** Change-ringing permutations may feel like opaque math rather than a language players can think in. To test it cheaply, run a paper prototype with four numbered cards and a phone metronome. Give testers one message to encode under the neighbor-swap rule, and time how quickly they stop counting and start "hearing" the pattern.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P41

#### Nine Coils Cuju

**Logline:** Eleven village kickers hunt a river dragon across flooded terraces. Their only weapon is the burning pearl it wants back, and they fight it with passes, formations and set pieces.

**Core loop:**
- **Read the pitch:** Before each phase you pause and arrange your eleven on a living field of rice terraces, collapsed shrines and mud. You draw runs, passing lanes and marking assignments around the dragon's coils.
- **Lure with the pearl:** In real time the dragon always chases whoever holds the pearl. You pass to drag its head where you want it, into a narrow gorge or across a fire-ditch. Holding the pearl too long gets your player crushed.
- **Strike with set pieces:** The pearl is the only thing that wounds the beast. You score by kicking it into exposed scales, an eye, or the open throat. A rehearsed corner routine can rip a coil open. A missed volley leaves your striker in its jaws.
- **Bleed the bench:** Injuries carry over. Broken legs, burned arms and lost players stay lost. You substitute from the bench mid-hunt and rebuild formations around who is left.
- **Between hunts:** You recruit from villages, train set pieces, and choose which terraces to sacrifice to flooding.

**Story & setting:** Every century the dragon Jiaolong wakes to reclaim the pearl a village stole from it. Cuju, the ancient kicking game, began as the ritual that held it at bay. Your team is the last trained squad. Each "match" is a season-long hunt down a river valley, ending at the dragon's spring.

**Ambience:** The look is ink-wash brushwork stained with lantern red and arterial red, with rain sheeting across the pitch. Drums keep a match rhythm, and their tempo rises as the dragon closes in. Bones crack audibly on tackles and the crowd of villagers wails from the ridges.

**Biggest risk:** One beast always chasing the ball could become predictable kiting, not tactics. To test it cheaply, paper-prototype a single terrace on a grid with dice-driven dragon lunges and see whether players form real plans or just pass in circles.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P42

#### Bucket Brigade
**Logline:** A turn-based tactics game in which you organise townspeople into chains to fight fires in a city made of paper.

**Core loop:**
- Fire spreads on a grid according to wind, material, and slope.
- Place townspeople in chains from wells to the fire. A chain moves water at the pace of its weakest link.
- Tear down buildings to make firebreaks. Owners object, and your reputation suffers.
- Rally exhausted citizens with speeches. Some will run, loot, or rescue relatives on their own.
- Between fires, lobby for wells, wider streets, and stone walls.

**Story & setting:** In an invented city of lacquered paper and cedar, you are the newly appointed fire warden. Fires are frequent, and some are set deliberately. The merchants' guild resists rebuilding in stone. Over the seasons the city reshapes itself through politics and ash.

**Ambience:** Woodblock-style art, ink smoke, and fire rendered in reds and golds. The sounds are wooden clappers, shouts, and crackling eaves. The mood is frantic communal effort followed by grief.

**Biggest risk:** Spreading fire could become simple prediction maths. To test it, build a board game using dice for wind and see whether the citizen-behaviour cards create real dilemmas.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P43

#### Thirteen Scars

**Logline:** A crew of desert thieves robs the ossuary-vaults of a dying sun-god, fighting guards by building mahjong hands in which every meld is a martial technique and every fear is a tile you must learn to play.

**Core loop:**
- Each heist room is a table. You and each guard draw and discard stance tiles (Wind, Sand, Bone, Ember suits) in turns, and each turn is one beat of a fight.
- Lay down melds to strike. A three-tile run of Sand is a sweeping leg throw, and a pung of Ember is a palm strike that knocks a guard into the light.
- Claim a guard's discard to steal his technique mid-swing, the way you'd call "pung" at a table.
- Getting hit puts Flinch tiles in your hand, dead weight that blocks your melds. Hold three Flinch tiles and you can declare them as a "Faced Fear" kong, your crew member's strongest move.
- Complete a full hand to "go out": the vault seal breaks and the crew grabs the loot before the alarm bell finishes ringing.

**Story & setting:** The Cinder Reach is a cracked badland under a sun that is slowly dying and still burns. Its priests store the god's relics in bone fortresses guarded by monks who fight by fixed forms. Your crew are washouts expelled from those same monasteries: a stammering lockbreaker, a one-handed brawler, and a lookout who freezes at sudden noises. Each one's flaw is built into their tile set. Between heists, the crew practices in a ruined cistern, mixing tiles to invent unnamed techniques and give them silly names.

**Ambience:** The palette is bleached ochre against soot-black ruins. Heat shimmer blurs the tile faces, and the guards' skull masks drip wax. The sound is clacking tiles, wind-bells and distant temple drums. The crew's banter is warm and loose against the oppressive dark.

**Biggest risk:** Players who don't know mahjong may find the hand-building opaque, so fights feel slow instead of like kung fu. **Cheap test:** Run a paper prototype with 40 tiles, a 2-second turn timer, and each meld physically acted out. Measure whether new players can name their next strike by the third round.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P44

#### Method
**Logline:** A cooperative rhythm game in which 4–8 players ring church bells on a Mars colony, where low gravity makes every bell swing slowly.

**Core loop:**
- Each player handles one rope by pulling on the stroke, checking at the balance point, and letting the bell rise.
- Follow the "method," a pattern in which bells swap their order each row. You must hold your own path through the pattern while hearing everyone else's.
- In Martian gravity, a bell takes 4.4 seconds per swing, so mistakes surface late and are hard to correct.
- A conductor calls changes in real time, and the band has to adapt.
- Successful peals earn dust-seals for the tower and more bells for the ring.

**Story & setting:** The colony's founders shipped a ring of eight bells from a demolished English church, and nobody remembered how to ring them. Your band teaches itself from scanned manuals. Peals mark births, deaths, and the first crop. A funeral peal for a founder is the game's emotional peak.

**Ambience:** A rust-red dome, a cramped ringing chamber, and sallies on the ropes worn shiny. The bells drown out everything else. Lag and swing produce a slow, overlapping roar. The mood is concentration and communal sweat.

**Biggest risk:** The swing lag may feel like input delay rather than weight. To test it, have three people ring a prototype on gamepads with a visual rope and see whether they recover from mistakes or just give up.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P45

#### Knock Twice for Tin

**Logline:** In 1790s Cornwall, you take the night shift alone in a haunted tin mine, chipping ore by candlelight while bargaining with mischievous knockers. By morning, every blunder you made is in the parish broadsheet.

**Core loop:**
- **Listen and point:** Click along a cross-section of the mine, drawn like an engraved geology plate. Knocks from inside the rock hint where ore lies, or where trouble is.
- **Mine by clicking:** Each click chips the seam and peels away a layer of hatched linework. Underneath might be tin, a fossil, an old miner's tobacco tin, or a sleeping knocker you really shouldn't wake.
- **Solve the knockers' requests:** The little spirits want odd things: a crust of pasty, a hummed tune, a boot turned backwards. Combine what you've dug up to pay them, and they'll knock you toward a rich lode.
- **Watch the candle:** One tallow candle burns as the shift clock. Drafts, drips and pranks shorten it. When it's gone, you climb out with whatever you hold.
- **Read the morning paper:** A woodcut broadsheet reports your night: *"NIGHTMAN FOUND WEARING BUCKET; CAPTAIN UNAMUSED."* The headlines feed tomorrow's quotas, rumours and new puzzles.

**Story & setting:** You are Wenna Pascoe, new hire at Wheal Grace, an unlucky mine whose last three nightmen quit. The day crew leave at dusk and bolt the shaft behind them. Below, the knockers run their own economy of grudges and favours. Over twelve nights, Wenna works out why the mine is unlucky: a buried lease, a cheated spirit, and a mine captain with a very clean conscience on paper.

**Ambience:** The game is black ink on cream rag paper, with crosshatched shadows that thicken as the candle shrinks. You hear dripping, pick-taps, the hiss of the wick and the knockers' syncopated rapping, sometimes in answer to your own whistling. The tension is a held breath rather than a scream: something might happen, and it's often silly.

**Biggest risk:** Clicking to mine could become rote filler between puzzles. To test it cheaply, build a paper prototype where players tap face-down cards in a grid while a facilitator knocks on the table, and see whether people follow the knocks or click at random.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P46

#### Lantern Cup

**Logline:** Manage a cuju club of small, frightened spirits through an afterlife league. Bargain with rival gods over each match's rules, then win turn-based games played in realms where time runs wrong.

**Core loop:**
- **Recruit:** Wander lost corners of the realms and sign stray spirits (a paper crane, a teapot ghost, a fox kit). You recruit one by hearing the fear that keeps them from passing on.
- **Parley:** Before each fixture, sit across a tea table from the rival owner, a minor god. Trade clause cards: pitch size, turn limit, which hour the realm's clock is stuck on, player loans, and the wager. Every concession spends Face, which you also need for later negotiations.
- **Play:** Turn-based cuju on a grid. Move, pass, juggle and shoulder-check, each costing action points. A spirit next to its fear (fire, deep water, its old master's mask) freezes unless a teammate stands beside it.
- **Settle:** Losers pay the wager, sometimes with a player. A spirit that scored while facing its fear unlocks its Courage Form. The league table and your Face carry into the next round.

**Story & setting:** You are a drowned ball-boy promoted to club owner by the Bureau of Unfinished Souls. Each away ground is its own realm. In Ninth-Hour Marsh, the clock rewinds one turn every three, so goals can unhappen. In the Mirror Court, your formation plays against a reversed copy of itself. At the Banquet of Endless Dusk, players age a year per turn. Win the Lantern Cup and your squad may cross the river. Lose, and they become lanterns lighting the stadium.

**Ambience:** Woodblock-print pitches with lantern-red goals, chubby spirits with ink-blot eyes, and contracts sealed with a thumbprint of blood. Guzheng plucks mark each pass, and drums swell during the parley. The crowd's applause softens into whispers when a frozen player trembles.

**Biggest risk:** The parley could feel like menu bookkeeping cut off from the match. To test it cheaply, run a paper prototype with clause cards and a chessboard pitch, and watch whether players argue over clauses because they can picture how each one changes the play.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P47

#### Rounds and Calls

**Logline:** As the last bell-ringer in a snowbound alpine village, you compose and ring mathematical bell patterns that loosen avalanches on purpose, but every pattern also carries a meaning the villagers below can hear.

**Core loop:**
- **Survey:** Snowshoe the slopes by day, push probes into the snowpack, and mark which layers hum when you strike a tuning fork. Each of the tower's six bells resonates with different slopes.
- **Compose:** In the ringing chamber, arrange rows of bell orders on a chalk grid. Real change-ringing rules apply: each row may swap only adjacent bells, and no row may repeat. A pattern's rhythm determines which cornices crack and in what order.
- **Ring:** Pull the ropes in time, alternating handstroke and backstroke. Pull early and two bells swap by accident, which rewrites your pattern mid-peal and shifts where the snow falls.
- **Watch and answer:** From the tower window, watch the slides run. A clean release opens a pass. A bad one buries a woodshed or a road. The next morning, villagers act on what they think you announced.

**Story & setting:** In 1891 the old ringer falls from the tower on the first night of a winter that seals the valley shut. Only you know his notebook of "quiet methods," patterns that release snow safely. The village knows only the public language of the bells: a wedding peal, a death knell, the fire alarm. Releasing the slope above the mill needs the same row sequence as a funeral for a man still alive, and he is not pleased. Late in the winter, a doctor's sled waits at the north pass while a child runs a fever. The only pattern that drops the cornice blocking the doctor's route is the fire alarm. If you ring it, the whole village pours into the street, directly under the second slope.

**Ambience:** The palette is graphite and bone-white, with lamplight in the windows below. The tower creaks, the ropes rasp, and after each peal comes a long silence before a distant crump of snow. The mood is lonely and procedural, like a night shift spent holding responsibility for people who can't see you.

**Biggest risk:** Composing permutations could feel like math homework rather than a tense act of authorship. To test it cheaply, give playtesters six handbells, a paper slope map with hidden pitch-to-slope links, and one villager card, then see whether they enjoy deducing patterns and arguing about consequences.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P48

#### The Penny Riposte

**Logline:** In a fog-choked Victorian city stuck on the last night of its oldest penny arcade, you settle every street brawl with Bartitsu, a real Victorian cane-fighting style, where each parry is the answer to a trivia question.

**Core loop:**
- An opponent's attack is a question. A cane-swing yells "Which parlour game did the city ban in 1891?" Four answers hang on your four guards: high, low, left and right.
- Parry the right guard to counter. Pick the wrong one and you take the hit. Chain correct answers into combos, such as three history answers for a sweep or a pun answer for a taunt.
- Wander the market between fights. Eavesdrop on hawkers, read posters and play the arcade's coin-op automata to pick up the facts future enemies will ask about.
- At midnight the Great Clock chimes "CONTINUE?" and the evening restarts. You keep your knowledge, so this time you answer instantly where before you guessed.
- Experiment freely. Answer wrong on purpose, throw a question back at an enemy, or shout a riddle to start a crowd brawl, and watch how the evening changes.

**Story & setting:** Gaslit Ashgrave is a city of omnibuses, gargoyles and fishmongers. Tonight old Mr. Fennimore's Penny Arcade is due to be demolished, and he has wired his Grand Quizzing Engine into the cathedral clock so the evening never ends. Gangs, constables and pickpockets all settle scores by "quiz-duel," a custom of the city. You are a Bartitsu instructor who has to learn the whole city by heart, then decide whether to break Fennimore's loop or help him say goodbye.

**Ambience:** Ink-and-sepia streets lit by flickering arcade bulbs, with chalked high-score tables on the brick walls. The soundtrack mixes the crowd's chatter, cartwheels, a barrel organ playing chiptune-like melodies and the clack of cane on cane. The mood is mischievous, a city-sized pub quiz where getting it wrong is half the fun.

**Biggest risk:** Fights could feel like a multiple-choice menu wearing a costume. To test this cheaply, paper-prototype it with four floor pads as the guards and a reader calling out questions at a tempo, and see whether players feel like they are dodging or just picking.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P49

#### Paper Limbs of the Ten Courts

**Logline:** A murdered courier brawls through the ten courts of the underworld in a body made of burned paper offerings, where every arm, leg and mask is a political favor that marks whose side he is on.

**Core loop:**
- **Brawl** through a court's district in a three-lane side-scroller: juggle bailiffs, grab ghosts, and hurl clerks into incense furnaces.
- **Graft** paper limbs at the Effigy Market between stages. Each part comes stamped with a judge's seal and carries its own moves. An Ox-Head leg adds a stomp launcher. A Fox Magistrate arm adds a counter-throw.
- **Read the room.** Enemies react to your seals. A faction's guards pull punches against its own patrons and go berserk against its rivals. Witnesses who survive report what you wore. Scraping a seal off mid-fight hides your allegiance but weakens the limb.
- **Pocket leverage.** Knocked-out officials drop ledger pages. You can spend them to unlock side gates, or plant them so that bosses turn on each other mid-battle.
- **Mend.** Damage to paper parts persists between stages. New parts arrive only when your living family burns offerings, which happens on an irregular schedule.

**Story & setting:** You died carrying an unsigned verdict that decides which of the Ten Kings rules the underworld next. Every court's judge wants it, and every judge offers you a better body to carry it to their desk. Rebirth requires the Tenth King's stamp. To get there, you climb through tribunals, debt-mines and river-ferry checkpoints while deciding whose limbs you will wear in front of whom. In one scene, the Third Court's judge watches you finish his bailiffs with his rival's arm, and he quietly closes the bridge behind you.

**Ambience:** The world is built from layered cut-paper sets, with ink-wash fog and gold-leaf seals glowing on your body. The soundtrack is erhu, temple blocks, the rustle of paper on every hit, and courtroom gongs that announce whose territory you are in. The mood is courteous menace: officials bow to you while bargaining.

**Biggest risk:** The faction systems could turn into menu bookkeeping that stalls the brawling. To test this cheaply, greybox one stage with two rival-sealed arms and enemies that react to them, then watch whether players swap limbs mid-fight for tactical reasons or ignore the seals entirely.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P50

#### Plain Hunt

**Logline:** In a quarantined valley where church bells are the only way to talk to the outside world, you lead a team of exhausted bell-ringers who encode news into rhythmic peals and decode the faint replies drifting back from neighboring villages.

**Core loop:**
- **Receive** a message from the village below: a death count, a request for salt, a warning about a man crossing the ridge.
- **Compose** it as a peal. Each word maps to a sequence of bell-order swaps. In real change ringing, adjacent bells trade places each row, so you build sentences by chaining legal permutations on a pegboard.
- **Ring** the peal in real time. You call "swap 2 and 3" while ringers haul ropes on beat. Tired ringers drag their pulls, and a botched row garbles a word.
- **Listen** at the tower window as replies arrive late and thinned by wind. You transcribe the bell order you think you heard and decode it, guessing at the gaps.
- **Decide** what to send, conceal, or soften. Your ringers are villagers too, and they react to what they ring.

**Story & setting:** It is a fictional northern valley in the 1600s, sealed by plague. The vicar is dead, so you, the tower captain, control the only voice the village has. Over one winter, messages reveal that the neighboring village is lying about its own sickness, that a smuggler is trading through the woods, and that someone in your band is ringing extra changes at night to a listener you can't identify. One scene: at dusk you must ring "eleven dead" to the town that supplies your grain, knowing they may stop sending it. Your youngest ringer begs you to call a different row.

**Ambience:** The setting is a cold stone ringing chamber lit by one lantern, with frayed red-and-white rope sallies rising into darkness and breath visible between pulls. Sound carries the game: the creak of wheels overhead, the counted rhythm of ringers' feet, and replies arriving seconds late, faint and smeared by weather. The mood is tense and intimate, with long silences between rings.

**Biggest risk:** Encoding meaning through permutations could feel like abstract arithmetic instead of speech. To test it cheaply, run a paper prototype with numbered cards, a metronome, and two players in separate rooms exchanging three-word messages, then see whether a mistake feels like a misheard word or just a wrong answer.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P51

#### Pollen Testimony

**Logline:** A retired beekeeper in a 1920s Alpine village investigates a disappearance by reading the pollen her bees carry home, because the flowers they visit reveal where people have been.

**Core loop:**
- **Release** a hive's foragers at dawn. They fly about 3 km, and wind and weather bend their routes.
- **Collect** pollen loads at dusk and **examine** them under a brass microscope. Matching grain shapes against your hand-drawn botanical atlas tells you which plants, and therefore which meadows, gardens or windowsills, the bees visited.
- **Plant** marker flowers on purpose. Sow a rare red gentian behind the mayor's barn, then watch for its pollen on a suspect's coat, in a letter's envelope, or on the honey a neighbor sells you.
- **Pin** findings on a wall map with string. Then **confront** villagers over coffee, offering pollen evidence they can't explain away.
- **Advance** the season. Flowers bloom and fade on a fixed calendar, so evidence that exists in May is gone by August.

**Story & setting:** Spring 1924, the valley of Hohwald. The postman, Anselm, never returned from his round, and the police from the city ruled it a fall into a crevasse. Agathe, 71, half-blind and widowed, knew him since boyhood and does not believe it. Over one year she learns that half the village had reasons to intercept his mailbag: a smuggling route over the pass, a forged inheritance, a love affair. The final answer depends on which flowers you chose to plant and when.

**Ambience:** The village is painted in muted gouache, and the screen softens at the edges to suggest Agathe's failing eyesight. Through the microscope everything turns sharp and saturated, as alien as coral. The soundscape is the hive's hum, which shifts pitch with the colony's health, plus cowbells, church bells and wind. There is no score, except a zither one villager plays at night, which changes as the year goes on.

**Biggest risk:** Pollen deduction could feel like opaque pixel-hunting, with players unable to tell a clue from noise. **Cheap test:** Build a paper prototype with printed pollen cards, a village map and three marker flowers. Ask five players to solve a single "who visited the chapel?" mystery in 20 minutes and note where they get stuck.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P52

#### Grudge Gallery

**Logline:** Retired fighter aces fly restored warplanes through a shuttered aviation museum at night, stealing exhibits in 5v5 heists. Every shootdown hands out a grudge that you can chase or sell for a tailwind.

**Core loop:**
- Pick an ace (the Balloon Buster, the Night Witch, the Crop-Duster Deadeye). Each has a one-seat plane, a primary gun and two signature tricks: flak umbrella, smoke-writing decoys, a barrel-roll parry.
- Fly through the halls: under the hanging bomber, around the propeller rotunda and out through the skylight into the city. Grab exhibits (medals, nose-art canvases, a general's flight log) and carry them to your team's loading dock.
- Getting shot down gives you a **Marker** on the ace who did it. Downing that ace pays double, but it hands them a Marker on you.
- At the night watchman's desk in the gift shop, a fence buys Markers and exhibits. Selling a grudge clears it and gives a **Tailwind**: a burst of speed and a loop-the-loop with free aim. Fencing stolen pieces mid-match funds your team's plane upgrades.
- The team with the most fenced value wins when the dawn janitor arrives.

**Story & setting:** The war ended ten years ago. The air force sealed its history in the Meridian Aerodrome Gallery and sent its pilots home. The aces drift into card rooms and crop-dusting work. Then someone starts holding Gallery Runs: after-hours races where old squadmates and old enemies fly the same planes they once shot each other down in. Each hero's bio card and museum plaque tells who downed whom in the war, so the old grudges are already printed on the walls.

**Ambience:** The halls are mostly dark: amber display lights, rain-streaked skylights, propeller shadows sweeping across marble. A walking upright bass carries the score. A muted trumpet rises when you hold three or more Markers, and the band breaks into an open swing chorus when you sell them.

**Biggest risk:** Players may ignore the fence and just chase Markers, which turns matches into deathmatch. To test cheaply, run a greybox build with two Tailwind strengths and measure how often players sell grudges versus cash them in.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P53

#### The Almanac
**Logline:** A deduction game in which you write weather forecasts that farmers stake their harvests on.

**Core loop:**
- Gather evidence such as barometer readings, bird migrations, onion-skin thickness, correspondents' letters, and old records.
- Write predictions for the coming months, tuning how precise and how confident they are.
- Publish them. Villages plant, marry, and travel according to your words.
- When the real weather arrives, you gain or lose readers, and sometimes face angry visits.
- Refine a growing set of private theories, some of which are superstitions.

**Story & setting:** In a fictional 18th-century kingdom, rival almanac-makers compete for royal patronage. A volcano somewhere over the horizon is about to cause a "year without summer." The only clue that warns you is red sunsets reported in letters.

**Ambience:** Ink, quills, and a printing press. Gameplay alternates between your study and vignettes of the countryside. The sounds are rain on leaded glass and press clacks. The mood is scholarly pressure and moral weight.

**Biggest risk:** Weather might feel random rather than something you can deduce. To test it, write a hidden ruleset of a few causal patterns, give players a spreadsheet of signs, and check whether accuracy improves over ten rounds.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P54

#### SIXFOLD DROP

**Logline:** Squads raid a giant tumbling stone die. Every reload rolls the dice socketed in your gun, and you can only escape when your number lands face-up.

**Core loop:**
- **Drop** into the Cube, a dungeon the size of a city block. Each of its six faces is a different floor: a flooded shrine, a furnace, a library, and so on. Two rival squads drop in with you.
- **Shoot and loot dice.** Your gun has a three-slot chamber. Each reload rolls the dice in it, and the faces decide your next clip: flame rounds, ricochets, a shotgun burst, or a blank. Rare dice carry better faces. You find "loaded" dice on elites.
- **Survive the tumble.** Every 90 seconds the Cube rolls. Floors become walls, loot slides, and enemies and players fall. A pip-chime gives you four seconds of warning to grab a ledge or ride the fall into enemies below.
- **Nudge the roll.** Shoot the glowing pip-crystals on a face's edges to tip the next tumble toward your squad's assigned number. Rivals can shoot the same crystals to tip it toward theirs.
- **Extract** when your number lands on top. You then sprint to the sky-hatch before the next roll. Die and you lose every die in your chamber. Your stash dice are safe.

**Story & setting:** Above a cloud-sea, gods once gambled with fortress-sized dice. One of them fell and never stopped rolling. Licensed "Pipjumpers" dive into it for god-dice, which are worth fortunes in the floating towns. The Cube's caretaker spirits treat every raid as a game they are winning.

**Ambience:** Saturated cel-shaded colour, speed lines on every dash, and huge comic-panel freeze-frames when a tumble begins. The music is J-rock that shifts key with each face. Each die roll gets a sharp clack and a stadium-like crowd roar from the spirits.

**Biggest risk:** Random reloads could make gunfights feel unfair instead of tense.

**Cheap test:** Build a greybox arena with reload-rolling guns and a visible "next roll" preview. Check whether players start timing their reloads on purpose.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P55

#### The Grudge Hourglass Court

**Logline:** Rule a desert empire's court as its undying Sand Empress. Every enemy you kill on the dunes becomes a future enemy, and every grudge your generals carry is a skill you can equip.

**Core loop:**
- **Hold court:** Each season, petitioners kneel before your throne with feuds. Pick which clans to back, which to punish, and which generals to send.
- **Fight on the dunes:** Grid battles on badlands that shift every turn. Wind pushes sand ridges, noon heat drains stamina, and mirages hide true unit positions until you scout them.
- **Ink a grudge:** When a unit falls, its ghost leaves a "grudge seal." Tattoo seals onto your generals to customize them with new skills, stances and curses. A general carrying a slain spearman's grudge gains his lunge but takes extra damage from that man's kin.
- **Turn the hourglass:** End the session and flip the court's giant sandglass. While you're away, years pass. Orphans grow up, caravans pay tribute, and grudges ripen on both sides.
- **Return to harvest:** Collect the matured seals, then face the heirs. Their builds are shaped by how you killed their parents.

**Story & setting:** You are an empress bound to a jade throne in a dying oasis city, cursed to outlive every dynasty she crushes. The court is a mosaic of conquered clans whose sons serve you while remembering whose blood is on your sand. You can "bury" a grudge at the Salt Shrine. This ends a revenge line forever but destroys the skill it granted. The empire stays stable only as long as you are willing to fight weaker.

**Ambience:** Red-ochre ink-wash dunes under a white sun, lacquered court screens, and fox-spirit mirages flickering at the edge of the battle grid. Guqin and wind chimes play over the hiss of falling sand. The mood is patient and quiet, like a tea ceremony held over a mass grave.

**Biggest risk:** Returning heirs may feel like arbitrary difficulty spikes rather than consequences you caused. To test this cheaply, run a paper prototype with three battles, logging each kill method and printing the matching heir's build card. Then ask players whether they can name which kill created which threat.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P56

#### The Plain Hunt

**Logline:** You conduct a band of bell-ringers in the last standing church tower of a flooded fen village, calling bell swaps so fishing boats lost in fog can steer home by sound.

**Core loop:**
- **Listen:** Each boat out on the water follows one bell's pitch. Fog thickens and shifts, and you hear oars, shouts and hull scrapes that tell you roughly where each boat is.
- **Call:** Your six ringers sound their bells in a fixed rotation. You change the order only by shouting adjacent swaps ("Two to three!"), following the rule of real change ringing. A boat steers toward its bell when that bell rings first or last in a row.
- **Plan ahead:** Bells are heavy. A call takes effect two rows later, so you commit before you know where the boats will drift.
- **Manage the band:** Ringers tire, miscount and argue. A late pull throws the row out of order, and you must call a recovery or lose a boat into the reed beds.
- **Between nights:** Patch the tower, train new ringers, and learn named methods: swap patterns that work as reusable tools.

**Story & setting:** East Anglia, 1740s. The dykes broke, and the parish of Saint Wendreda is now open water with one tower standing in it. The surviving families live on boats tied to the bell-frame and fish for eel at night. Every season the fog comes earlier and the band gets smaller. Some ringers leave for dry land, and some boats don't return. A drainage engineer arrives offering money to pull the tower down for stone. Each night you ring for the remaining families, and you decide whether the tower is worth keeping.

**Ambience:** The view is first-person from the ringing chamber. You see candlelight, worn sallies swinging, and a slit window showing gray nothing. The sound mix is the game: bells bleed through fog with delay and muffling, and distant voices come back distorted. The mood is tired, communal and stubborn.

**Biggest risk:** Change-ringing permutations may feel like abstract math rather than steering boats, which would cut the link between your calls and the people on the water.
**Cheap test:** Run a paper prototype. Seat six people with numbered cards in a row and have a conductor call swaps against a metronome. Move three tokens across a fog map based on which card is first or last. Then watch whether players start thinking about the boats instead of the numbers.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P57

#### Palimpsest
**Logline:** A forensic puzzle game in which you recover erased texts layered on a single medieval manuscript.

**Core loop:**
- Examine pages under different lights. UV, raking light, and infrared each reveal different layers.
- Trace faint letterforms, matching them against scripts you learn across centuries.
- Reconstruct missing words using grammar, context, and cross-references between pages.
- Every recovered layer reveals another author: a monk, a merchant, a heretic.
- Decide what to publish, knowing that some texts endanger living people.

**Story & setting:** In a fictional desert monastery, a single book has been scraped and rewritten five times over 800 years. You are a visiting conservator. The deepest layer appears to be a woman's account of founding the monastery, which was later erased. The current abbot wants it to stay erased.

**Ambience:** Dim cells, close shots of vellum, and soft lamplight. The sounds are wind, distant chant, and the scratch of your stylus. The mood is investigative and hushed.

**Biggest risk:** Reconstructing text could feel like a spelling test. To test it, prototype a page with three overlapping layers and see whether players enjoy guessing words from context.


**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P58

#### The Ninth Question

**Logline:** A disgraced fighter climbs back through the five masters who burned her school, in a text-only world where every blow is a question and every parry is a correct answer.

**Core loop:**
- **Read the duel.** Each fight unfolds as terse prose: *"Magistrate Oru shifts his weight. His left hand drops. He asks: In what year did the Salt Treaty fall?"* A visible countdown sets the strike's speed.
- **Parry by answering.** A right answer blocks. A fast right answer opens a counter. A wrong answer or a timeout lands the hit, which costs breath (health) and one of your three stances.
- **Strike by choosing a stance.** Tiger asks hard questions on a short timer. Crane asks easy ones but chains combos. Serpent picks the category. Each villain has a weak discipline, so you strike where they flinch.
- **Train between duels.** In the ruined dojo you drill question decks with your one surviving teacher. Drilled categories become "techniques" with longer timers when you defend in them.
- **Confront.** At zero breath, the beaten master must answer one final question you write yourself, about the night the school burned. Their answer changes who you hunt next.

**Story & setting:** In the river-city of Kesh, blood feuds are illegal, but scholar-duels are sacred. Combat is a formal exchange of questions under temple law, and the loser forfeits everything. Twelve years ago, five masters rigged a duel, framed your teacher, and torched the school. You come back with a scarred memory and a notebook of their specialties: law, poisons, astronomy, poetry, war. The last master asks questions about *you*.

**Ambience:** Black screen, white serif text, sentences that tighten as the timer shrinks. Sound is sparse: breath, a struck drum on each hit, silence before the final question. It plays like a fight scene told by a radio narrator who knows someone is going to die.

**Biggest risk:** If players simply don't know the answers, the fight feels like a failed quiz rather than a lost duel. To test cheaply, run a paper prototype with a phone timer and a narrator reading the prose aloud, then check whether wrong answers feel like taking a hit or like being stupid.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P59

#### The Wake
**Logline:** A deckbuilder set at an Irish wake, where the cards are stories told about the dead.

**Core loop:**
- Draw story cards, which are anecdotes, jokes, or confessions.
- Play them to shift the room's mood between grief, laughter, and anger.
- Mourners react, adding their own cards and sometimes contradicting yours.
- Unlock hidden stories by combining memories.
- The night ends when the room's mood settles. The mood decides how the family will remember the dead man.

**Story & setting:** In a contemporary rural Irish farmhouse, a family gathers for their patriarch's wake. Each relative carries a different version of him, kind or cruel. You are his youngest daughter, deciding which version of him survives the night.

**Ambience:** A kitchen full of people, a fire, and too much tea. The sounds are murmuring, laughter, and a fiddle tune from the corner. The mood is warm, bitter, and messy.

**Biggest risk:** The mood system may feel abstract. To test it, run a paper deck of 30 story cards with four players and see whether the room's emotional swings feel earned.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5

---

## P60

#### Last Wing Standing

**Logline:** Captain a street-league club in a citywide sport where twenty crews storm a downtown museum after hours, broker sworn alliances between galleries, and race to be the last team holding a relic when the final wing goes dark.

**Core loop:**
- **Draft and train** your five-runner club between matches: sign rookies off rooftop courts, set positions (Carrier, Tagger, Envoy), and spend sponsor money on footwork drills.
- **Drop in** through skylights. Each match, a live DJ in the atrium sets the BPM, and dashes, vaults and tags that land on the beat hit harder and travel farther.
- **Negotiate** mid-match. Your Envoy walks a white sash into a rival gallery and offers a pact: shared corridors, a swapped relic, a joint push on the leader. You seal it with a handshake emote and an Honor Seal.
- **Survive the closures.** Wings shut on the musical drop, and any team caught inside is out. Betraying a sealed pact is allowed, but the city sees it.
- **Return to the clubhouse**, where your Honor rating shapes who will sign with you, which sponsors stay and which clubs will ever deal with you again.

**Story & setting:** In the city of Vell, the Night Run began as a protest: kids sneaking into the Grand Civic Museum to "return" art to the people. Now it's the city's biggest league, broadcast on every billboard. You inherit a failing neighborhood club whose founder broke a pact in the famous '09 final and shamed the district. Your duty is to rebuild the name one honest handshake at a time, or win dirty and live with it.

**Ambience:** Marble halls lit in club-neon, with crowd chants leaking through the windows from the packed plaza outside. Sirens, trams and street vendors fade into the mix whenever you near the exterior walls. Each match peaks as the bass drops and steel shutters slam in rhythm.

**Biggest risk:** Diplomacy may stall the pace, with players chatting while the beat keeps pushing. Test it cheaply with a paper prototype: eight players, a metronome, and a 10-second timer for each pact.

**Rating:** originality _/5 · coherence _/5 · want to make it _/5
