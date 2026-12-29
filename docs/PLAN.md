# Plan: Rocket Knowledge

Written on 27 December 2026. Nothing is built yet, apart from one small test (section 7).
It builds on [Ship Knowledge](https://ship.ehcrea.com/) and [Aircraft Knowledge](https://aircraft.ehcrea.com/): their
code, `LEARNINGS_AND_SPEC.md`, plans and git history were read for this.

## 1. The idea

Rockets explained for curious beginners and students, in plain words, with drawings you can open up. By the end a visitor can
**design a rocket, launch it, and understand why it stays in orbit**.

One line connects everything: *thrust → fuel → mass → stages → speed → orbit → coming home*.

What is new compared with the sister sites: ships and aircraft are mostly about **parts**. Rockets are mostly about **numbers that
fight each other**. So labs and the launch matter more here, and a long list of vehicles matters less.

## 2. Decisions, with the default used if you don't mind

| # | Question | Default |
|---|---|---|
| 1 | Address | `rocket.ehcrea.com`, repository `ehcrea/rocket-knowledge`. Neither exists yet |
| 2 | Real names? | **Yes**, for rockets that have flown: history makes no sense without them. Own schematic drawings, no logos, no agency emblems. The rocket you fly is our own design |
| 3 | "Let's go to space!" | A 3D launch to orbit, with exercises and "Show me". No scores, as on the other sites |
| 4 | Languages | EN, TR, NL, DE from the first release |
| 5 | When does it go public? | After session 7: 4 rockets, 12 lessons, history, the builder and the launch. Not after 50 vehicles |
| 6 | Licence | As on the aircraft site: MIT for code, CC BY-NC-ND 4.0 for content |

## 3. What we learned, and what changes because of it

| Learned on the other sites | On the rocket site |
|---|---|
| Everything in one script grew too big. Compressed, `app.js` is now 900 kB (ship) and 1,180 kB (aircraft). Splitting languages, 3D models and games came late on the ship site, and not yet on the aircraft site | **Start from the ship code**, which loads those on demand. Go one step further: each rocket's and each lesson's drawing is its own file too |
| The menu is full. At a window 1,211 px wide, both sites hide tabs behind an arrow, including the game | At most **six** tabs, languages in one small menu, About in the footer. Checked in German first |
| The front page came three weeks late; visitors landed on a ship without an introduction | Front page in the first release |
| Both sites added questions and deeper material afterwards, lesson by lesson | Every lesson is born complete: steps, questions, "Go deeper", sources, words |
| The games needed repairs for shaking, slow phones and overlapping buttons | Reuse the solved parts from day one (section 7) |
| Changing an English text loses its three translations | English is finished and checked first; translation is the last step of each session |
| Facts were corrected afterwards (four in the ship review of 26 December) | Every number has a source or a test before it goes in |
| "Future" subjects age quickly | The labels **Flying today / Being tested / Still an idea**, and one dated box per lesson |
| The spec was copied to the aircraft site and the copies drifted apart | This repository links to the ship spec and writes down only the differences |
| Still open on both sites: a check by an expert and by native speakers, and tests on a real phone | Ask people **before** the public release (section 10) |

**Kept as it is:** one design file with generators, plain data tables, translation by text, 2D and 3D sharing coordinates and part
numbers, automatic checks, links to every state, offline use, reduced motion, own fonts, no libraries, no copied pictures.

## 4. The sections

Your eight subjects, and where each one lives:

| Tab | Contains | Your subjects |
|---|---|---|
| **Rockets** | Vehicles, engines and structures with numbered parts, in 2D and 3D | Materials, design |
| **How it works** | Lessons and labs in five groups | How they work, thrust, fuels, materials, design parameters, orbit |
| **History** | A timeline with rockets drawn to one scale | History |
| **Let's go to space!** | The launch | Let's go to space |
| **Glossary** | Words with a picture | |
| **Quiz** | As on the other sites, plus "Which came first?" | |

### Rockets

A rocket is long and thin, and looks nearly the same from the side and from above. The four views of the other sites do not fit.

- It is drawn **lying down**, nose to the right, so the existing drawing area, numbers and phone layout can be reused.
- Views: **Outside · Cut open · Engines from below · Stages apart**.
- The 3D model stands upright. "Peel away" and "Spread apart" already exist, and suit a rocket perfectly.
- The size comparison stands all rockets upright next to a person and a well-known tower.

| Release | Pages |
|---|---|
| **First** | Reusable two-stage rocket (our own, the one you fly) · V-2 · Saturn V · Soyuz · a liquid-fuel engine, cut open |
| **Later** | Space Shuttle · Ariane 5 · SLS · a small launcher · a solid booster · the Moon lander · a satellite · a tank wall · an ion engine |

### How it works

**Bold** = first release (12).

| Group | Lessons |
|---|---|
| **Thrust** | **Why a rocket goes up** (it does not push against the air) · **Inside a rocket engine** · **Why the nozzle has that shape** · Pumps and engine cycles · Steering a rocket |
| **Fuels** | **Choosing a fuel** (kerosene, methane, hydrogen, storable, solid) · Solid rockets · Keeping it cold · Electric and nuclear engines |
| **Design** | **The rocket equation** · **Why rockets have stages** · **The first eight minutes** (weight, air pressure, the turn) · Landing a booster |
| **Materials** | **Light and strong** (aluminium-lithium, steel, carbon fibre) · **Surviving the heat** (nozzles, heat shields) |
| **Orbit** | **Falling around the Earth** · **Which orbit for what?** · **Changing orbit** · **Coming home** · **Meeting and docking** · **Living in space** · **To the Moon and Mars** · Space junk · When things go wrong |

### Three labs

1. **Rocket builder**, the heart of the site. Choose payload, fuel, engines, number of stages and tank material. It shows mass, thrust
   against weight, and the speed the rocket can reach, and says in one sentence what is wrong: "Too heavy to leave the pad." Then **Fly it**
   opens the same rocket in Let's go to space!
2. **Nozzle lab:** change the size of the nozzle and the height; see the flame and the thrust change.
3. **Orbit lab:** Newton's cannon, then burns forwards and backwards; see the orbit change shape.

### History

About 25 moments, from Chinese fire arrows to this year. Each has a drawing, two or three sentences and a link to a rocket or lesson.

- **Honest:** the V-2 was a weapon, built by forced labourers. Challenger and Columbia are told calmly, with what was learned.
- **Not one country's story:** China, Russia, Germany, America, Europe, India, Japan and Türkiye. Lagâri Hasan Çelebi's flight of 1633 is
  labelled as a legend; Türkiye's first astronaut flew in 2024.
- "This year" is one dated box, so that one text can be updated.

## 5. Limits on the content

- Principles and history only. **No recipes, mixing ratios or building instructions** for propellants or motors, and nothing on weapon guidance.
- Agency logos and emblems are left out. [NASA](https://www.nasa.gov/nasa-brand-center/images-and-media/) allows most of its pictures for education, but not its insignia. We draw everything ourselves anyway.
- Failures and deaths are never a joke or an effect in the game. A failed launch stops, explains why and offers "Try again".

## 6. How it is built

- Copy from the **ship** site: the renderer, build, translation scripts, 3D viewer, on-demand loading, lesson and question kits.
- Copy from the **aircraft** site: the "Go deeper" panels and calculators, link pictures per language, and most of the game.
- New: cache prefix `rk-`, preview port 8767, a night-sky look with the same fonts and orange accent, so the three sites read as a family.
- One physics file for lessons, labs, builder and game, so they can never disagree. Every number on the site is tested against it.
- Links between the three sites, both ways, in the footer.

| Compressed size | Limit | Ship / aircraft today |
|---|---|---|
| First visit, English | **350 kB** | 900 / 1,180 kB (`app.js` alone) |
| Another language, extra | 120 kB | 215–224 kB on the ship site |
| One rocket with its drawings | 25 kB | |
| One lesson with questions and lab | 35 kB | |
| The game | 120 kB | 89 kB (sailing) |
| One 3D model | 40,000 triangles, built in 150 ms | the same |

## 7. Let's go to space!

You stand at the pad with our own two-stage rocket. Count down, launch, tip over gently, drop the first stage, reach orbit, and look down.

### The proof (session 2, 27 December 2026): yes, it works as planned

Fly it at `tools/spikes/launch.html`; add `?fps` for the drawing speed. English only, and not linked from the site. The parts the game keeps are
`tools/game/ascent.js` (physics, pilot) and `launch.js` (picture, instruments, controls). Tests: `tools/tests/launch.test.mjs`.

| Question | Measured |
|---|---|
| Does anything shake? | No. In orbit the rocket's place on the screen wobbles by 0.001 of a point. Handing whole-Earth numbers to the graphics chip would give 6.7 points |
| Is it fast enough? | Apple M3, best quality: 3.5 to 5.6 ms a picture at 1920 × 1200, 2.4 to 3.1 ms at phone size (563 × 1218). Lower levels take over by themselves. **Not measured on a real phone** |
| Same flight on every screen? | Yes: identical at 30, 60 and 144 pictures a second and at Time ×4 and ×10 |
| Exact orbit | Back at its start within 1 m after ten turns |
| "Show me" | Orbit of 195 × 200 km after 8 min 19 s, 15.2 t of fuel left |
| How exact must the tip-over be? | 4° to 9° reaches orbit if the rest is flown well; 7° to 7.5° is best; 9.5° falls back |
| Can it be steered by hand? | Two flights through the page, one with keys and one with touch, reached orbit, steered by a script that looks at the dial now and then. Of 200 simulated pilots who react late and misread the dial, 100% succeed; twice as clumsy 95%, three times 73%. **No person has tried it yet** |
| Losses on the way up | Gravity 872, drag 45, steering 602 m/s. Real: Saturn V 1534 / 40 / 243, Titan IV 1442 / 156 / 65 ([Georgia Tech, from Humble, Henry and Larson](https://seitzman.gatech.edu/classes/ae4451/vehicle_acceleration.pdf)). Drag is right for its size; the split between gravity and steering differs, so no lesson should quote it |
| Size, compressed | 21 kB, and 17 kB for the rocket model, of the 120 kB limit |

**Simplified on purpose:** the flight stays in one plane; the Earth is a ball; the first stage eases off by itself; the second engine starts by itself;
the wind limits how far the nose can turn, but the rocket never breaks. The map of the Earth is drawn by hand, true to a few degrees.

**Left for session 6:** exercises, translation, sound, controller, full screen, a livelier launch site, and its place in the site.

### Exercises

| # | Exercise | Lesson | When |
|---|---|---|---|
| 1 | Lift off | Why a rocket goes up | First release |
| 2 | Tip over at the right moment | The first eight minutes | First release |
| 3 | Drop a stage | Why rockets have stages | First release |
| 4 | Reach orbit, then stop the engine: why don't you fall? | Falling around the Earth | First release |
| 5 | Climb from 200 to 400 km (two burns, about 116 m/s together) | Changing orbit | First release |
| 6 | Fly the rocket you built | The rocket equation | First release |
| 7 | Come home through the air | Coming home | Built in session 8 |
| 8 | Land the first stage | Landing a booster | Built in session 8 |
| 9 | Dock with a station | Meeting and docking | Done, session 15 |
| 10 | Land on the Moon | To the Moon and Mars | Session 16 |

### Hard parts, tried first (session 2)

| Problem | Answer |
|---|---|
| The Earth is 12,700 km wide and a bolt is 1 cm: numbers on a graphics chip are too coarse, and things shake | Keep positions in double precision and draw everything relative to the camera |
| Near and far do not fit in one depth range | Draw the Earth and sky first, then the rocket with its own range |
| One orbit takes 88 minutes | Speed up time; without thrust, follow the exact orbit instead of small steps |
| Steering to orbit is hard | Help is on at first, in the controls only and never in the physics; you switch it off later |
| Space is empty, so speed cannot be seen | The map and the orbit line are as important as the view outside |

**Reused from the other games:** drawing between physics steps, automatic picture quality, the layout function, touch, controller, full screen
on iPhone, "Show me", start card, sound off at first.

## 8. Sessions

Each one ends with something you can look at, and stops for your "Ship it".

| # | Result | Size |
|---|---|---|
| 1 | **One of everything:** the empty site with on-demand loading, our own rocket in all views and 3D, and the lesson "Why a rocket goes up", in four languages, on a phone | Large |
| 2 | **Proof of the launch:** Earth, sky, a simple rocket, all of section 7's hard parts, measured | Large |
| 3 | Lessons: engine, nozzle, rocket equation, stages. The **Rocket builder** | Large |
| 4 | **History**, with V-2, Saturn V and Soyuz in 2D and 3D | Large |
| 5 | Lessons: three on orbit, and the first eight minutes. Orbit lab | Medium |
| 6 | **Let's go to space!** exercises 1 to 6, instruments, touch, "Show me" | Large |
| 7 | Lessons: fuels, light and strong, heat. The engine page, nozzle lab, front page, quiz, glossary. Review, then **public** | Large |
| 8 | **Coming back:** exercises 7 and 8, the lessons "Coming home" and "Landing a booster", Falcon 9 and a crew capsule | Large |
| 9+ | Meeting in orbit (exercise 9, done in session 15), the Moon (exercise 10), more rockets, chosen after seeing what visitors like | |

**Session 1 was built on 27 December 2026** (first visit 105 kB of the 350 kB limit). New in the method: every lesson picture is drawn twice, wide and upright for phones; the 3D view names its parts at the sides.

**Session 2 was built on 27 December 2026:** the game stays 3D. It found one wrong number: the first stage's gas speed in space did not fit its thrust
(311 s, now 304.3 s in `phys.js`; no text used it).

**Session 3 was built on 27 December 2026:** four lessons (engine, nozzle, rocket equation, stages) and the Rocket builder at `#build`. First visit 121 kB; the new lessons 12 to 15 kB each.
- **One set of formulas:** lessons, builder and launch all use `phys.js`. The builder's own setting is exactly our rocket (11.6 km/s in the builder, the same within 1% in the simulated flight).
- **What orbit needs:** 9.3 km/s. Many simulated flights at a thrust of 1.3 to 1.8 times the weight needed 9.2 to 9.4. The tests fly 24 designs: the builder's verdict was right each time.
- **Estimates of ours:** tank weights follow the volume; steel tanks 1.4 times and carbon fibre 0.7 times as heavy as aluminium; engines lift 150 times their weight; the fuel is shared between stages in a fixed way. The page says that these are estimates.
- **For session 6 ("Fly it"):** the best tip-over depends on the design: about 4° at 1.3 times the weight, 7° at 1.45, 14° at 1.6, 23° at 1.8. The green mark is fixed at 7°, so it must adapt. The launch knows only two stages; one and three must be added.

**Session 4 was built on 28 December 2026:** the History page (28 moments, and ten objects to one scale), V-2, Saturn V and Soyuz in 2D and 3D, and a rocket chooser. First visit 138 kB; each rocket 6 to 9 kB, the history pictures 12 kB, the three 3D models together 6 kB (9,200 to 22,600 triangles).
- **Quiz:** each round now has four questions on parts, four on lessons and two "Which of these came first?". Deaths and weapons are left out of that game.
- **V-2:** its page and the history both say that it was a weapon built by prisoners; a test guards this. It has no "Stages apart", because it has one stage.
- **Simplified:** the insides are drawn from published sizes, not from plans, and the page says so. Tank ends, pipes and engine details are roughly right.
- **Text to renew:** the last moment (Artemis II) carries "Written in December 2026".
- **For session 5:** the orbit lessons can link to Sputnik, Gagarin and the space station in the history.

**Session 5 was built on 28 December 2026:** the lessons "The first eight minutes" (`climb`), "Falling around the Earth" (`fall`), "Which orbit for what?" (`orbits`) and "Changing orbit" (`change`), and the Orbit lab at `#orbit` and `#orbit/push`. First visit 154 kB; the new lessons 14 to 19 kB each.
- **Orbit lab:** Newton's cannon (1 to 12 km/s, 200 km up) and pushes forwards and backwards from 400 km, with three goals. Everything is to scale; the paths are exact, and tests check them against small steps.
- **"The first eight minutes"** is our own rocket's flight from `ascent.js`. If the rocket or its pilot changes, tests show which numbers in the text no longer fit.
- **Simplified:** no air at the height of the cannon; for the satellite the air begins at 80 km; a push happens in one moment. The page says so. The orbits in "Changing orbit" are drawn too large, and the picture's description says so.
- **For session 6:** `PHYS.orbit`, `coast` and `push` can serve the exercises in orbit.

**Session 7 was built on 28 December 2026:** the lessons "Choosing a fuel" (`fuels`), "Light and strong" (`light`) and "Surviving the heat" (`heat`), the engine page (`#rockets/motor`, 16 parts, 2D and 3D), the Nozzle lab (`#nozzle`) and the front page. First visit 174 kB; the new lessons 12 to 18 kB each.
- **Nozzle lab:** one engine of our first stage with any nozzle, from the ground to 80 km. It agrees with the engine's own thrust on the ground and in space. Where the gas leaves the wall is a rule of thumb (0.35 times the air pressure); the page says so.
- **Review:** all pages in four languages, wide and phone; keyboard, reduced motion and offline for the new pages. Two dead source links were replaced. German now uses "Brennstoff" for fuel and "Treibstoff" only for fuel and oxygen together.
- **Not done before going public:** a real phone, a real game controller, the sound, a flight steered by a person, and native speakers for Dutch and German.
- **The address:** GitHub shows no verification of `ehcrea.com` (28 December 2026).

Session 1 decides the look and the method; session 2 decides whether the game is possible as described. If session 2 disappoints, the game
becomes a side view with the same physics, and the rest of the plan stays as it is.

## 9. Facts

**Checked on 27 December 2026.** The news items must be checked again on the day they are used.

| Subject | What was found |
|---|---|
| Artemis II | Four people flew around the Moon and landed on 10 April 2026: [NASA](https://www.nasa.gov/news-release/nasa-welcomes-record-setting-artemis-ii-moonfarers-back-to-earth/) |
| Artemis III | Now a test in Earth orbit, planned for 2027. The first landing moves to Artemis IV, planned for 2028: [NASA](https://www.nasa.gov/missions/artemis/artemis-iii/nasa-outlines-preliminary-artemis-iii-mission-plans/), [Astronomy](https://www.astronomy.com/space-exploration/nasa-overhauls-artemis-adds-second-mission-before-first-lunar-landing/) |
| Starship | Reports say booster and ship were both caught on 21 and 22 December 2026: [Space.com](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt). **Sources disagree** whether a ship had been caught before |
| Launches in 2026 | About 303 to 307 attempts so far: [Orbit Codex](https://orbitcodex.com/tracker/launches), [Flight Atlas](https://www.flightatlas.org/history/2026/statistics) |
| Orbit figures in this plan | Worked out in `ascent.mjs`: 7.79 km/s and 88 min at 200 km; 7.67 km/s and 92 min at 400 km |

**Checked on 27 and 28 December 2026 for session 4:**

| Subject | What was found |
|---|---|
| Saturn V | 111 m, 13 flights, 2,822 to 2,965 t at launch: [NASA table](https://www.nasa.gov/wp-content/uploads/static/history/SP-4012/vol3/table1.24.htm) |
| Soyuz | 49.5 m, 10.3 m wide, 310 t: [ESA](https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/PromISSe/Facts_about_the_Soyuz) |
| V-2 | 14 m, 12.5 to 13 t: [designation-systems.net](https://www.designation-systems.net/dusrm/app4/v-2.html). More people died making it than by its use: [Smithsonian](https://airandspace.si.edu/stories/editorial/wonder-weapons-and-slave-labor), [USHMM](https://encyclopedia.ushmm.org/content/en/article/dora-mittelbau-overview) |
| History dates | Each moment on the page names its own source. Dates of landings and launches are local where sources give two (Falcon 9: 21 December 2015, in UTC the 22nd) |

**Checked on 28 December 2026 for session 5:**

| Subject | What was found |
|---|---|
| Apollo 12 | Lightning 36.5 and 52 seconds after lift-off: [NASA](https://science.nasa.gov/resource/lightning-strikes-twice/) |
| Gemini 4 | Tried to reach its spent stage and gave up after using about 42% of the fuel: [NASA](https://www.nasa.gov/mission/gemini-iv/), [Wikipedia](https://en.wikipedia.org/wiki/Gemini_4) |
| Newton's cannon | Printed in 1728; on the Voyager records: [Wikipedia](https://en.wikipedia.org/wiki/Newton%27s_cannonball) |
| Syncom 3 | Launched on 19 August 1964, first geostationary satellite: [CelesTrak](https://celestrak.org/columns/v04n07/). Carried the Tokyo Olympics, but was not the first television across the Pacific: [Wikipedia](https://en.wikipedia.org/wiki/Syncom) |
| Kinds of orbits | [ESA](https://www.esa.int/Enabling_Support/Space_Transportation/Types_of_orbits), [NASA](https://science.nasa.gov/earth/earth-observatory/catalog-of-earth-satellite-orbits/) |

**Checked on 28 December 2026 for session 7:**

| Subject | What was found |
|---|---|
| Methane | Zhuque-2 was the first rocket with methane to reach orbit, on 12 July 2023 |
| Centaur, Atlas | Centaur's first flight failed in May 1962; an Atlas lost its pressure and collapsed in May 1963 (the latter rests on Wikipedia alone) |
| Shuttle | The new tank of 1998 was 7,500 lb (3.4 t) lighter; the tiles were 94% air: NASA |
| Tank wall, 2.2 mm | Our own calculation: 3 bar, 300 MPa, 4.4 m wide |

**Checked on 28 December 2026 for session 8:**

| Subject | What was found |
|---|---|
| Soyuz TMA-11 | Came back steeply on 19 April 2008: [IEEE Spectrum](https://spectrum.ieee.org/internal-nasa-documents-give-clues-to-scary-soyuz-return-flight), [Wikipedia](https://en.wikipedia.org/wiki/Soyuz_TMA-11) |
| Coming home | [ESA](https://www.esa.int/articles/the-return-home), [Wikipedia](https://en.wikipedia.org/wiki/Atmospheric_entry) |
| Falcon 9 | [SpaceX](https://www.spacex.com/vehicles/falcon-9/), [landing tests](https://en.wikipedia.org/wiki/Falcon_9_first-stage_landing_tests), [April 2015](https://www.planetary.org/articles/20150414-dragon-crs-6-first-stage) |
| Not confirmed by machine | The pages of AIAA, Make and UPI refuse automatic checks (403) |

**Still to check before building:** sizes and weights of later rockets, typical losses during
a launch, and Turkish space terms (find an official word list, as DHMİ's was for aircraft).

## 10. Checks

- As on the other sites: number spacing, all texts translated, tests for each lesson, lab and 3D model, wide screen and phone, reduced motion,
  keyboard.
- New tests: energy stays constant in orbit, the result is the same at 30 and 144 frames a second, "Show me" completes every exercise, and builder and game
  give the same speed for the same rocket.
- **From you, before the public release:** a try on a real phone, and if possible someone who works with rockets and a native speaker each for
  Dutch and German to read the lessons.
- The domain needs one DNS record for `rocket.ehcrea.com`, like the two you have.

## Session 6: result (28 December 2026)

"Let's go to space!" is a section of the site: six exercises (`#space`, `#space/<id>`, `#space/own/<design>`), in four languages.

- **Physics (`tools/game/ascent.js`):** one to three stages; tip-over worked out for each rocket by trial flights; drag sized to the rocket. A rocket pushing less than 1.1 times its weight is not let go. The first stage never pushes more than twice the launch weight.
- **The builder now flies each design** (`ASCENT.verdict`, `ASCENT.most`) in place of comparing with 9.3 km/s, which was wrong near the limit: 30 of 98 designs chosen there. In 1,120 random designs, 13 differed from the full flight, all designs that only just made it and were called "too slow"; none was promised an orbit it missed. The line for "enough" was moved slightly after that run.
- **Game (`tools/game/launch.js`, `.css`, `.py`):** sent to the browser as `game/launch.js`, only when an exercise is opened. Its place in the page is `<rk-game>`, which `dc-runtime.js` leaves alone.
- **Tests:** "Show me" finishes every exercise; failures are explained; builder and flight agree for one, two and three stages (`builder.test.mjs`).
- **Checked in a browser on this Mac:** exercises 2, 4 and 5 flown by a script with keys, 3 and 4 with touch; phone size upright and sideways, reduced motion, offline, full screen.
- **Not checked:** a person flying it, a real phone, a real game controller, how the sound sounds, native speakers.
- **Marks for finished exercises** last until the page is reloaded: nothing is stored on the visitor's device.

## Session 8: result (28 December 2026)

"Coming back" was chosen as the first part of the later work; there was no visitor feedback to choose by.

- **Physics (`tools/game/back.js`):** a capsule coming home from 400 km, and our first stage landing on a ship 582 km away, with drag, lift, shield heat and engine that throttles itself. Every number in the two lessons comes from these flights (`tools/tests/back.test.mjs`).
- **Exercises 7 and 8** (`#space/home`, `#space/land`) use the same page, controls and "Show me" as the others.
- **Pages:** Falcon 9 (17 parts) and a crew capsule of our own design (16 parts), in 2D and 3D.
- **Mended on the way:** a wrong Turkish form ("kademimiz") and the 3D buttons "Whole rocket" and "Whole engine", which stayed English in the other languages.
- **Not checked:** a person flying it, a real phone, a real game controller, how the sound sounds, native speakers.
- **Checked in a browser on this Mac:** both exercises flown to a good landing by a script with key events; four languages, wide and phone size; reduced motion; offline. Drawing takes as long as in the published version (compared side by side on a busy Mac).
- **Left for later:** exercises 9 (dock) and 10 (Moon), and the other later pages and lessons.

## Session 9: result (28 December 2026)

A review of the interface, asked for by the owner, who saw many glitches in "Let's go to space!".

- **What was wrong in the game:** eight equal grey buttons and a dial covered the lower half; two exercises were almost black; "Show me" of "Come home" waited about a quarter of an hour; messages and the last card covered the craft and the instruments; the player had to manage time; nothing showed progress.
- **The game now:** one orange button for the next action, two arrows when they are needed, a ring round the craft with a green gate instead of the dial, numbered steps, one line of advice, short messages at milestones, a camera that keeps the craft clear of the instruments, "Skip ahead" that stops by itself before the next decision, and a pause card.
- **What was wrong on the site:** cards with nothing but text, a front page that hardly showed the game, a quiz that opened empty, one endless glossary column.
- **The site now:** pictures on the cards (`tools/pics.mjs`), a front page that leads with the launch, a glossary with letters and columns, a quiz that starts at once.
- **Lost connections:** when a script failed to arrive, the page stayed on its plain text, or a lesson had no picture. `RK_GET` tries up to four times.
- **Tests:** `play.test.mjs` runs "Show me" of seven exercises on the page's own clock: success, no step back, under 170 s, no more than 25 s without anything new.
- **Checked in a browser on this Mac:** four languages, wide, upright and sideways phone size; overlaps and cut-off text; reduced motion; offline; every third script request cut off. Drawing takes as long as in the published version.
- **Not checked:** a person flying it, a real phone, a real game controller, how the sound sounds, native speakers.
- **Still long:** the history page (solved in session 10).

## Session 10: result (28 December 2026)

Asked for: the SpaceX rockets, many more rockets of the world, and an interactive timeline.

- **Rockets of the world** (`#rockets/world`): 57 rockets to one scale, sorted, filtered and compared two by two. One table and one drawing each in `tools/drawings/world.py`; the size of every drawing is checked against the table when it is built.
- **Falcon Heavy** (13 parts) and **Starship** (18 parts), in 2D and 3D. The outer sizes and engines are published figures; the tanks inside Starship are worked out and simplified.
- **History** is a timeline to drag, play or step through. The field shows the rockets in use in that year. Four new moments: Falcon 1, Falcon Heavy, Crew Dragon, and the first whole Starship that came back.
- **Goes out of date first:** Starship, "Flying today" and last-flight years. All are written as of December 2026.
- **Left out:** Voskhod, because no reliable height was found. Shavit's payload differs a lot between sources (160 to 800 kg); about 300 kg is used.

## Session 11: result

Asked for by Eren: the game page starts with Lift off, the lessons are part of the flight, and the history is a story that scrolls, with a timeline in the footer.

- **Game page.** `#space` opens straight on exercise 1. The button at the top left of the picture lists all eight exercises; the same list with pictures is below the game. The page of eight cards is gone.
- **"Why?"** 34 moments in the flights (`NOTES` in `tools/game/launch.js`) offer the matching lesson step: its moving picture and text appear over the flight, which waits. Key I. It uses the texts and drawings of the lessons, so nothing is written twice.
- **History.** One section per moment. The picture, the year and the rockets of that year stay in view while the text scrolls; on a phone only the picture and the year. The address follows the reader.
- **Timeline** (`TICKS`, `lens` and `TALE` in the page). A bar for every year since 1900 and for the four dates before; its height is the number of our rockets in use. A lens enlarges the bars around the reader's place, the pointer or the finger. Click, drag, arrow keys, or Play. A quiet year leads to the nearest moment.
- `dc-runtime.js` leaves every `rk-…` element alone, attributes included: otherwise each redraw removes the timeline's keyboard settings.

### Session 12: moving pictures for the history (29 December 2026)

Asked for by Eren: better drawings in the history, with simple animations.

- **All 32 scenes are new,** with light, depth and a real place: a city wall, the Bosphorus at night, a snowy farm, a launch from the jungle. The rockets are the ones from "Rockets of the world", to their real shape.
- **Movement is CSS only** (classes `h-…`, only inside `.shot`). Every scene is complete when it stands still, for visitors who ask for less movement. The preview on the timeline stands still.
- **Calm scenes** (V-2, Laika, 1967, Salyut, Challenger, Columbia) move only with light, water and the turning Earth. `history.py` and a test guard this.
- **Corrected:** Falcon 1 and Ariane fly by day, the first Shuttle at sunrise; the Falcon 9 stage lands without a nose; inside the space station nobody wears a spacewalk suit.
- **Size:** 25 kB, right at the limit. Shades, stars, the Earth, palms and smoke are shared in `history-tones`. A new scene has to reuse them, or the file has to be split by era.
- **Not checked:** a real phone.

## Session 13: who flies to space? (29 December 2026)

Asked for by Eren: the space agencies and their programmes.

- **Page `#agencies`** (under History, no seventh tab): 28 programmes as bars on one timeline from 1957, a panel with a moving scene for the chosen one, seven groups (the Soviet programme and Roscosmos, NASA, JAXA, CNSA and CMSA, ESA, ISRO, and what they did together), and ten smaller agencies.
- **Data:** `AGENCIES`, `PROGS` and `MORE` in the page. Sixteen new scenes in `tools/drawings/agencies.py`; programmes with a moment in the history show that picture.
- **Rules:** no flags or emblems, a source for each entry, no ranking. The order is that of the first own orbit. Accidents are named for every country that had them.
- **Goes out of date first:** Artemis, Starliner, Gaganyaan, Tianwen-2, the number of Artemis Accords and "still running".
- **Mir in the history** (asked for by Eren, 29 December 2026): moment 33, in 1986 after Challenger. It uses the scene `agencies-mir`; `shotOf` knows that, so the history drawings stay under 25 kB.

## Session 14: the history reads itself aloud (29 December 2026)

Asked for by Eren, like on the aircraft site, with the same four voices (`tools/voice.json`).

- **Button "Read to me"** at every moment. It reads the year and title, the story and the note, then stops. With Play on, Play waits for the voice and the story reads on to the end. Scrolling to another moment, leaving the page or pressing Stop ends it.
- **Recordings** are made beforehand and live in `voice/`; the site never contacts the voice service. If a recording can't be loaded, a voice that lives on the visitor's device takes over; a remote voice is never used. The page says that a computer made the voice.
- **One take per moment and language**, cut at the long pauses by `tools/voice.mjs`. A changed text has a new key, so the test fails until that moment is recorded again.
- **Not checked by ear.** Eren listens; names and dates are the likeliest mistakes.

## Session 15: docking (29 December 2026)

Chosen by Eren: exercise 9, its two lessons and a space station page.

- **Exercise 9, "Dock with the station".** The station is 125 km ahead at 400 km, the capsule at 380 km. First push after 38 minutes, when the station is 47 km ahead; half a turn (46 minutes); second push. Then the flight jumps to 150 m behind the port, and the last metres are flown with four small pushes: forwards, brake, up, down. "Show me" takes about two minutes.
- **Physics** in `tools/game/back.js`: the real two-body orbits for the way there, and the Clohessy-Wiltshire equations beside the station. Without help, a push forwards also makes you rise. The small pushes between the second push and the last 150 m are left out, and the page says so.
- **Limits:** contact below 0.3 m/s, within half a metre. Real dockings are gentler (0.03 to 0.06 m/s). A first push may be a minute late; after that the flight ends and says why.
- **Lessons:** "Meeting and docking" (story: Soyuz T-13 and the dead Salyut 7) and "Living in space" (story: Valeri Polyakov). The numbers of the first are tested against the flight.
- **Page `#rockets/station`:** the International Space Station in 2D and 3D, 17 parts. Simplified: some modules and the visiting ships are left out.
- **Goes out of date first:** the crew of 7, the power, "Flying today" and the longest stay.
- **Not checked:** a real phone, and the new Turkish, Dutch and German texts by a native speaker.

## Session 16: landing on the Moon (29 December 2026)

Chosen by Eren: exercise 10, its lesson and a page for the Moon lander. SLS is not part of it.

- **Exercise 10, "Land on the Moon".** It starts 15 km up at 1.7 km/s, 500 km before the landing place. One button starts the engine; the computer brakes for about ten minutes (shown 30 times as fast), as it did for Apollo. At 160 m the visitor takes over: tilt left and right, sink slower and faster. Craters and rocks lie in the way; green ground is smooth enough. "Show me" takes under two minutes.
- **Physics** in `tools/game/moon.js`: the Moon's gravity and size, no air, and the weight, thrust and fuel of the Apollo 11 lander. With help the computer keeps the sink rate asked for; without help the visitor sets the thrust.
- **Limits:** contact below 3 m/s, under 1.2 m/s sideways, less than 10 degrees tilted, on smooth ground. The landing place is invented; it is not the real one of Apollo 11.
- **Lesson:** "To the Moon and Mars" (story: Eagle and the field of rocks).
- **Page `#rockets/lander`:** outside, cut open and 3D, 16 parts.
- **Tests** in `moon.test.mjs`. One of them is a visitor who does only what the messages say, with a reaction of 0.3, 0.7 or 1.1 seconds; it found that nobody said "sink faster" to a lander that hovered.
- **Not checked:** a real phone, and the new Turkish, Dutch and German texts by a native speaker.
