# Reference learning sources — learn the principle, create an original game

Expanded optional routes: [Next Level Game Art](NEXT-LEVEL-GAME-ART.md) — searchable history of all 94 publicly listed video/Short cards at snapshot and 51 description-based original exercises, no full transcripts. [East Asian game technology](EAST-ASIAN-TECH-REFERENCES.md) — Japanese, Chinese and Korean professional sessions/papers, five optional paid books (not required); select free public text/slides first. [Production defaults](PRODUCTION-DEFAULTS.md) governs zero additional cost.

**Read the route matching your task, not this entire catalog.** This is a source index of original developer talks, first-party manuals, original developer articles, official game galleries, curated UI archives, and published player/critic feedback. It is not an asset pack, a book or transcript dump, a requirement to browse every source, or permission to use another game's IP.

**Source verification:** links, titles and subject matter were checked against public pages or abstracts on 2026-12-24. A session entry below uses the speaker's published abstract, not a claim that its entire video was watched or transcript examined. The suggested exercises are independent applications for your own game, not quotations or exact implementations used by the source studio. Access, media and versions can change. Some GDC sessions require a subscription; use freely available abstracts, slides, written articles or publisher-authorized captions where possible. If inaccessible, mark that limitation and find another relevant public source. No copying or redistribution of copyrighted transcripts, clips, music, assets, UI art or protected imagery. Study the source at its origin; the fact an image can be downloaded does not provide a game-use license.

## Quick route for small workers

| Task | Open first | Optional second source |
|---|---|---|
| Main menu, visual identity, options, HUD and loading | UI library element filter + U1 or U2 | U3, U4 or U5 |
| Immersive horror / restrained sci-fi HUD | V1 and U6; gallery matched to camera | U4 or U7 |
| Dark fantasy isometric ARPG / inventory and loot | Diablo II / Path of Exile official galleries and IIG collections | D2, U3 |
| Survival / cozy refuge / exploration and progression | Valheim or Enshrouded official gallery + D1 | Level design book or E1 |
| Third-person responsive locomotion / combat | M1 + M2 | M3 or M4 |
| 2D / platformer game feel | M5 and M6 | M7 |
| Cinematic visuals and environmental atmosphere | V2 and V3 | E1, E2, V4 |
| Animated menu / transitions / actual load latency | U1 and P1 | P2, M8 |
| Art critique / character composition / readable screen | V1, V5 | UI gallery for intended role |
| Production or balancing | D1, D2, D3 or D4 | Creator written case study, no unrelated material |
| Accessibility and input | A1 or A2 | Engine manual for installed version |

## 1. Visual libraries and official media (reference-only)

### Curated actual UI and transitions

[Interface In Game — screenshot and video filters](https://interfaceingame.com/screenshots/) is a cross-platform archive of actual released-game screens and recorded UI clips; some early builds are explicitly identified as alpha or beta. At verification it showed 16,662 total entries across 407 game interfaces. The site says images and trademarks belong to their respective owners. Counts are a snapshot of the site's metadata, not thousands of reviewed images in this kit; categories overlap and include both stills and video.

| Open filtered collection | Site reported count* | Study focus |
|---|---:|---|
| [Main menu](https://interfaceingame.com/screenshots/?elements=main-menu) | 6,356 menu category | hierarchy, authored environment, focus and first action |
| [Loading](https://interfaceingame.com/screenshots/?elements=loading) | 496 | actual state messaging, legibility, transition continuity |
| [In game](https://interfaceingame.com/screenshots/?elements=in-game) | 5,375 | screen-space occupancy, contrast, danger and objective cues |
| [Inventory](https://interfaceingame.com/screenshots/?elements=inventory) | 1,285 | compare/inspect/equip, selection and readable item state |
| [Settings](https://interfaceingame.com/screenshots/?elements=settings) | 1,942 | input focus, remapping, presets, changes and restore |
| [Map](https://interfaceingame.com/screenshots/?elements=map) | 608 | routes, scale, landmarks, legend and navigation |
| [Start screen](https://interfaceingame.com/screenshots/?elements=start-screen) | 502 | first-use branding, prompt hierarchy, access |
| [Game interfaces](https://interfaceingame.com/games/) | 407 games | filter genre/theme/platform; compare one screen type |

*Category counts are not additive. The site links also contain characters, overlays, dialogue, progress, tutorials, level selection, quest, stats and skill trees. A model should open one relevant filter and select only 3–5 comparable screens/clips at a time.*

[Game UI Database](https://www.gameuidatabase.com/) — dedicated UI reference collection; the automated web reader was blocked at verification, so do not assume access or cite unverified category counts. Use the accessible Interface In Game filters instead where necessary. Do not mass-scrape either library or interpret any image as a licensed asset.

[OpenGame UI examples](https://opengame.io/gui/screen/main-menu) — explicitly described by the site as **original screens inspired by** real games, not literal screenshots of those games. If used as secondary concept references, label them synthetic/inspired; never present them as actual shipped-game evidence or a benchmark verdict.

### Specific shipped-game and early-build collections

| Game/source | Reference links | Question to answer in your original design |
|---|---|---|
| Marvel's Spider-Man (2018) | [Game collection](https://interfaceingame.com/games/marvels-spider-man), [main menu](https://interfaceingame.com/screenshots/marvels-spider-man-main-menu/), [loading](https://interfaceingame.com/screenshots/marvels-spider-man-loading/), [settings](https://interfaceingame.com/screenshots/marvels-spider-man-settings/) | What information is suppressed during rapid traversal and what appears only when necessary? |
| Resident Evil 2 (2019) | [Game collection](https://interfaceingame.com/games/resident-evil-2/), [start game](https://interfaceingame.com/screenshots/resident-evil-2-start-game/) | Can a tense inventory be readable without draining suspense from the world? |
| Resident Evil Requiem | [Game collection](https://interfaceingame.com/games/resident-evil-requiem/) | Compare map, weapon-selection information and limited attention under fear. |
| Diablo II: Resurrected | [Official classic/remastered presentation](https://diablo2.blizzard.com/en-us/), [technical-alpha collection](https://interfaceingame.com/games/diablo-ii-resurrected-technical-alpha), [inventory](https://interfaceingame.com/screenshots/diablo-ii-resurrected-technical-alpha-inventory/), [skill tree](https://interfaceingame.com/screenshots/diablo-ii-resurrected-technical-alpha-skill-tree/) | Learn silhouette, item hierarchy, scale and material identity; the archive is **technical alpha**, not current release UX. |
| Path of Exile | [Game collection](https://interfaceingame.com/games/path-of-exile/), [HUD](https://interfaceingame.com/screenshots/path-of-exile-ui/), [inventory](https://interfaceingame.com/screenshots/path-of-exile-inventory/), [crafting](https://interfaceingame.com/screenshots/path-of-exile-craft/) | How can dense progression remain searchable and usable in a small screen? |
| Path of Exile 2 | [Official December 2026 1.0 loading artwork](https://pathofexile2.com/en/news/14762) | How can the loading composition foreshadow the next region? The studio offers it as wallpapers, not as third-party game art. Design your own scene and text. |
| Valheim | [Official world and gameplay media](https://www.valheimgame.com/), [publisher press gallery](https://www.valheimgame.com/press/) | Contrast warm refuge, open meadows and danger; find a strong lighting and distance hierarchy instead of copying a scene. |
| Enshrouded | [Official screenshots and videos](https://enshrouded.com/en-US?v=1.0.24), [publisher press kit entry](https://enshrouded.zendesk.com/hc/en-us/articles/9295794827805-Press-Kit) | Build a distinct light language for safe rooms and tense expedition routes; inspect spatial readability around construction and foliage. |
| Hollow Knight | [Game collection](https://interfaceingame.com/games/hollow-knight/), [menu](https://interfaceingame.com/screenshots/hollow-knight-main-menu/), [inventory](https://interfaceingame.com/screenshots/hollow-knight-inventory/), [boss](https://interfaceingame.com/screenshots/hollow-knight-boss/) | Shape hierarchy, negative space, silhouette and readable boss actions. |
| Hades | [Game collection](https://interfaceingame.com/games/hades/), [in-game HUD](https://interfaceingame.com/screenshots/hades-in-game/) | Communicate high-speed interaction, status and rewards without clutter. |
| Cyberpunk 2077 | [Game collection](https://interfaceingame.com/games/cyberpunk-2077/), [HUD](https://interfaceingame.com/screenshots/cyberpunk-2077-interface/) | Keep coherent in-world visual language while distinguishing interactive elements from decoration. |
| Death Stranding | [Game collection](https://interfaceingame.com/games/death-stranding/), [menu and loading](https://interfaceingame.com/games/death-stranding/page/2/) | Treat travel, maps and persistent tasks as a coherent environment-aware interface. |
| Diablo IV | [Beta collection](https://interfaceingame.com/games/diablo-iv-beta/) | Compare evolving isometric interface choices; label beta versions as nonfinal. |

Official public developer media and storefronts can supplement the game's reference catalog, but promotional art may be edited, hide HUDs, use higher presets, photo mode or cinematic camera. Never infer runtime performance or gameplay quality from marketing images.

## 2. Primary game-developer talks and articles

Start with one talk selected by task, optionally pair with a current engine document. Each entry has a compact suggested transfer/test. `GDC` denotes the official session page, not a transcript. `Article` denotes first-party text. `Guide` denotes the author/publisher's own guide or playable example.

### UI / atmosphere / player-facing presentation

| ID | Source | Transfer experiment (original application) |
|---|---|---|
| U1 | [Working the Crowd: Engaging Players Through the User Interface](https://gdcvault.com/play/1017804/Working-the-Crowd-Engaging-Players) — Joe Kowalski, Double Fine, GDC 2013 | Make the title/menu communicate world, mood and purpose before the player moves. Test first-time choices with one player. |
| U2 | [God of War Ragnarök: Building the UI for a AAA Sequel](https://gdcvault.com/free/gdc-23/play/1029143/-God-of-War-Ragnarok) — Zach Bohn, Santa Monica Studio, GDC 2023 | Compare prior UI faults against your design goals; build one shared navigation/state system for menus, settings and overlays, then profile it. |
| U3 | [Tenacious Design and the Interface of Destiny](https://www.gdcvault.com/play/1023107/Tenacious-Design-and-The-Interface) — David Candland, Bungie | Test newcomer discoverability and experienced-player depth with a gamepad and mouse; avoid reusing Destiny's artwork or layout. |
| U4 | [Cyberpunk 2077: User Interface Challenges and Optimizations](https://gdcvault.com/play/1034160/User-Interface-in-Cyberpunk-2077) — Arkadiusz Antonik, CD Projekt RED, GDC Showcase 2023 | Measure the cost of many world-space UI instances. Compare event-driven and every-frame update approaches on your own hardware. |
| U5 | [UI Engineering Patterns from Marvel's Midnight Suns](https://gdcvault.com/play/1029385/UI-Engineering-Patterns-from-Marvel) — Joel Gonzales, GDC 2023 | Reuse the inventory, character and tutorial screen's common interactions with a maintainable composition layer; test back/focus/selection. |
| U6 | [Cutting Apart the Diegetic Interface of Hardspace: Shipbreaker](https://gdcvault.com/play/1027036/Cutting-Apart-The-Diegetic-Interface) — Vidhi Shah, Blackbird Interactive, GDC 2021 | Prototype in-world vs overlay telemetry for the same task, compare readability and immersion, and retain whichever players can actually use. |
| U7 | [Immersing a Creative World into a Usable UI](https://gdcvault.com/play/1025340/Immersing-a-Creative-World-into) — Steph Chow, GDC | Translate original lore into material, type and icon principles, then verify contrast, focus and legibility separately. |
| U8 | [Lessons from Building UI/UX in 2XKO](https://www.gdcvault.com/play/1035668/Lessons-from-Building-UI-UX) — Anran Li & Hyungjin Shin, Riot Games, GDC 2026 | Build an expandable interface without blocking active work; prove separate platform navigation and consistent transitions rather than rebuilding every screen. |

### Art direction / environments / visual critique

| ID | Source | Transfer experiment |
|---|---|---|
| V1 | [Critiquing Game Visuals: Common Problems and How to Solve Them](https://gdcvault.com/play/1026380/Critiquing-Game-Visuals-Common-Problems) — Ally Overton, Spry Fox, GDC 2019; [speaker slides](https://media.gdcvault.com/gdc2019/presentations/Overton_Ally_CritiqueingGameVisuals.pdf) | Specify the bad visual property (value grouping, readability, scale or composition), not merely “looks cheap.” Fix one underlying cause, render again and compare. |
| V2 | [Lighting Design for Level Designers](https://www.gdcvault.com/play/1016734/Lighting-Design-for-Level) — Robert Yang, GDC Europe 2012 | Plan light around intended player movement and emotional state; compare the same camera and path with two light treatments. |
| V3 | [Invisible Intuition: Blockmesh and Lighting Tips](https://gdcvault.com/play/1025179/Lev) — David Shaver & Robert Yang, GDC 2018; [speaker slides](https://media.gdcvault.com/gdc2018/presentations/DShaver_Invisible_Intuition_GDC2018.pdf) | Test intuitive navigation in a plain blockout before adding expensive materials. Make a route discoverable via shape, value, lighting and flow, not HUD arrows alone. |
| V4 | [Resident Evil Village: Game Design, Art Direction, and Graphics](https://www.gdcvault.com/play/1027542/-Resident-Evil-Village-Our) — Capcom, GDC | Prototype a tense route followed by genuine relief; inspect how the scene and timing support that emotional change. |
| V5 | [Evolving Worlds from the Crumbling Chaos: Darkest Dungeon II](https://gdcvault.com/play/1035493/Evolving-Worlds-from-the-Crumbling) — Marielle Fox & Colin Towle, Red Hook Studios, GDC 2025; [speaker slides](https://media.gdcvault.com/gdc2025/Slides/fox_marielle_evolvingworldsfrom.pdf) | Generate original variants constrained by an art brief and region palette. Inspect ten generated combinations for composition, identity and traversal. |
| V6 | [Ambient Diffuse Lighting in Ghost of Yōtei](https://gdcvault.com/play/1035740/Ambient-Diffuse-Lighting-in-Ghost) — Eric Wohllaib, Sucker Punch, GDC 2026 | Identify light-leak or ambient mismatch issues at scene boundaries before escalating to complex lighting systems. Use your actual renderer's diagnostics. |
| V7 | [Four Artists Use Substance 3D to Texture Clair Obscur: Expedition 33](https://www.gdcvault.com/play/1036061/Four-Artists-Use-Substance-3D) — Alan Reynaud & Mathieu Costat, Sandfall Interactive, GDC 2026; vendor-sponsored | Test a coherent cloth/stone/metal material family across three authored assets. Reduce redundant texture work without sacrificing hero detail. No need to purchase the presented vendor tool unless justified. |
| E1 | [The Level Design Book](https://book.leveldesignbook.com/) / [development process](https://book.leveldesignbook.com/process/overview) — open educational guide, under construction | Choose player intention → layout → blockout → playtest → detail. Use the authors' examples for analysis only (book license CC BY-NC-SA 4.0, check individual materials). |
| E2 | [Architecture in Level Design](https://www.gdcvault.com/play/1023554/Level-Design-Workshop-Architecture-in) — GDC workshop | Create a distinct original place through proportions, material, threshold, lighting and circulation; test movement and scale before ornament. |

### Motion / animation / game feel

| ID | Source | Transfer experiment |
|---|---|---|
| M1 | [Concrete Jungle Gym: Building Traversal in Marvel's Spider-Man](https://gdcvault.com/play/1026084/Concrete-Jungle-Gym-Building-Traversal) — Doug Sheahan, Insomniac, GDC 2019; [speaker slides](https://media.gdcvault.com/gdc2019/presentations/Sheahan_Doug_ConcreteJungleGym.pdf) | Observe movement tuning, then record your own intended path at constant input; compare responsiveness and smooth transitions between movement states. |
| M2 | [The Animation of Marvel's Spider-Man](https://gdcvault.com/play/1025971/The-Animation-of-Marvel-s) — Robert Coddington, Insomniac, GDC 2019 | Inspect traverse→stop→combat→recovery in a continuous clip; identify foot sliding, lost input and incorrect contact rather than judging a hero pose alone. |
| M3 | [Motion Matching and the Road to Next-Gen Animation](https://www.gdcvault.com/play/1023280/Motion-Matching-and-The-Road) — Simon Clavet, Ubisoft Montreal, GDC 2016 | Compare conventional blends and matching only if the actual project requires it and has suitable motion data; record transition cost, turn response and contacts. |
| M4 | [An Indie Approach to Procedural Animation](https://www.gdcvault.com/play/1020583/Inverse-Kinematics-for-Character-Animation) — David Rosen, Wolfire Games | Prototype a simple foot-contact system with a few poses. Measure motion quality and CPU cost; scale the method only when useful. |
| M5 | [Celeste & Forgiveness](https://www.maddymakesgames.com/articles/celeste_and_forgiveness/) — Maddy Thorson, original article | Test input buffering and contextual grace windows against an unassisted baseline. Keep challenge with intention, not missed controls. |
| M6 | [Platformer Toolkit](https://gmtk.itch.io/platformer-toolkit) and [Behind the Code](https://gmtk.itch.io/platformer-toolkit/devlog/395523/behind-the-code) — Mark Brown / GMTK, playable teaching example + author article | Alter a few movement variables, compare playback, then choose your own acceleration and jump timing. Study, do not import third-party source/assets without license review. |
| M7 | [Fluid and Powerful Animation within Frame Restrictions](https://www.gdcvault.com/play/1020971/Animation-Bootcamp-Fluid-and-Powerful) — Mariel Cartwright, Skullgirls / Lab Zero, GDC | Record original attack anticipation, contact and follow-through at intended frame rate; do not hide lag with excessive anticipation. |
| M8 | [Script to Screen: The Development Diary of Marvel's Spider-Man](https://www.gdcvault.com/play/1026526/Animation-Bootcamp-Script-to-Screen) — Brian Wyser, Insomniac, GDC | Storyboard a short original cinematic; compare camera cut continuity, character staging, timing, skip behavior and transition to playable state. |
| M9 | [Game Feel: Why Your Death Animation Sucks](https://www.gdcvault.com/play/1022759/Game-Feel-Why-Your-Death) — Nicolae Berbece, Those Awesome Guys | Make a simple death/retry flow readable and responsive, compare feedback layering; keep effects and motion controlled rather than overwhelming action. |
| M10 | [Designing Celeste](https://www.gdcvault.com/play/1024307/Level-Design-Workshop-Designing-Celeste) — original development team, GDC 2017 | Stage teach/test/remix encounters and connect them to a narrative arc. Test one corridor before making many rooms. |

### Production / loops / engagement / actual runtime performance

| ID | Source | Transfer experiment |
|---|---|---|
| D1 | [Valheim: Vikings, Roadmaps & Buying a Horse During Early Access](https://www.gdcvault.com/play/1034494/Independent-Games-Summit-Valheim-Vikings) — Jonathan Smårs, Iron Gate, GDC 2024 | Separate promised features from validated builds; write a small release milestone and inspect whether it meets real player expectations. |
| D2 | [Designing Path of Exile to Be Played Forever](https://www.gdcvault.com/play/1025784/contactUs) — Chris Wilson, Grinding Gear Games, GDC 2019 | Build reusable systems and distinct replayable decisions; test one original loop before expanding procedural combinations. Never infer live service is required for every game. |
| D3 | [Slay the Spire: Metrics Driven Design and Balance](https://www.gdcvault.com/play/1025731) — Anthony Giovannetti, Mega Crit, GDC 2019; [speaker slides](https://media.gdcvault.com/gdc2019/presentations/Giovannetti_Anthony_SlayTheSpire.pdf) | Collect encounter decisions and failure conditions in a local test. Change only one rule; determine if tests and player impressions agree. |
| D4 | [Hi-Fi RUSH: Finding Our Positive Gameplay Loop](https://gdcvault.com/play/1034256/Developing-Hi-Fi-RUSH-Backwards) — John Johanas, Tango Gameworks, GDC 2024 | Choose desired player emotion first, then connect mechanics to it; lower unfair entry barriers without removing mastery. |
| D5 | [Hades FAQ](https://www.supergiantgames.com/blog/hades-faq/) — studio article; [actual patch history](https://www.supergiantgames.com/blog/hades-updates/) | Keep a satisfying failure-to-progression loop and advance narrative from real play decisions; identify which update fixed which observed problem. |
| D6 | [Ghost of Yōtei: Clues and Camping, Guided Exploration Through a Non-Linear Open World](https://gdcvault.com/play/1035695/) — Sucker Punch, GDC 2026 | Design an original way for a wandering player to discover a critical story element without a forced route; test alternate paths. |
| P1 | [Zen of Streaming: Building and Loading Ghost of Tsushima](https://www.gdcvault.com/play/1027545/Zen-of-Streaming-Building-and) — Sucker Punch, GDC 2021 | Profile cold/warm loads separately; measure player-visible stalls and seek fewer redundant requests with actual engine streaming tools. |
| P2 | [Space-Efficient Content Packaging for Horizon Forbidden West](https://www.gdcvault.com/play/1029311/Space-Efficient-Content-Packaging-for) — Jan-Jaap Fahner, Guerrilla, GDC 2023 | Inventory data dependencies and package size; test whether reuse or deliberate duplication benefits loading on your target hardware rather than guessing. |

### Accessibility and tools

| ID | Source | Transfer experiment |
|---|---|---|
| A1 | [Game Accessibility Guidelines: basic](https://gameaccessibilityguidelines.com/basic/) — collaborative professional guide | Model visual contrast, text, input, remapping and subtitle needs as testable requirements. |
| A2 | [Xbox Accessibility Guidelines](https://learn.microsoft.com/gaming/accessibility/guidelines) — official Microsoft Game Dev resource | Test chosen input/accessibility cases from the relevant guideline on actual build and intended screen size. |
| T1 | [Unity 6 UI Toolkit](https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements) — Unity manual | Inspect the current project system; create shared data-bound controls and verify profiler events. |
| T2 | [Godot UI](https://docs.godotengine.org/en/stable/tutorials/ui/index.html) — engine manual | Use the native focus, layout, themes and scaling workflow for the installed version. |
| T3 | [Unreal UMG UI Designer](https://dev.epicgames.com/documentation/en-us/unreal-engine/umg-ui-designer-for-unreal-engine) — Epic official docs; dynamic page may not resolve in a text-only reader | Open the native docs matching the actual engine version; use its existing project architecture. If inaccessible use the existing kit's Unreal native skill. |

## 3. Review and storefront research routes — player experience, not technical prescriptions

Use review channels to identify recurring player experience and optimization concerns. Reviews are subjective, may refer to outdated builds, and may mix preferences, pricing, bugs, hardware, multiplayer player count, or incomplete sections. A high aggregate score does not certify a specific solution, game mechanic, framerate, or image. Never substitute critic claims for a build measured on specified hardware.

- [Steam store](https://store.steampowered.com/): game metadata, original publisher screenshots and patch notes; [Steamworks user reviews documentation](https://partner.steamgames.com/doc/store/reviews) explains review scoring and restrictions. Use positive and negative recurring findings, filter date/version/playtime when available; do not copy the review corpus or solicit/manipulate reviews. Follow [official access documentation](https://partner.steamgames.com/doc/webapi/IUserReviewsService?language=english) only if authorized and supported.
- [PC Gamer reviews](https://www.pcgamer.com/reviews/) — original editorial reviews, concrete praise and frustration in individual play. Read actual game review, not headlines alone.
  - [Valheim 1.0 review](https://www.pcgamer.com/games/survival-crafting/valheim-review/) and [developer interview](https://www.pcgamer.com/valheim-developer-says-zelda-and-skyrim-were-bigger-influences-than-survival-games/): one writer's experience with refuge, exploration and progression; developer explains choices about survival friction. Compare warm-refuge and dangerous-world design with original tests.
  - [Enshrouded 1.0 review](https://www.pcgamer.com/games/survival-crafting/enshrouded-1-0-review/) and [cross-title survival comparison](https://www.pcgamer.com/games/survival-crafting/valheim-vs-runescape-dragonwilds-vs-enshrouded/): conflicting opinions on building, combat and grind are useful hypotheses. Test whether your own progression loops feel meaningful rather than copy a review conclusion.
- [Metacritic games](https://www.metacritic.com/game/) — aggregation/discovery, not first-party technique. Use it to find named original reviews, then inspect the original review and platform/date; do not average incompatible scores into a new claim.
- [Game Developer](https://www.gamedeveloper.com/) and [GDC Vault free content](https://gdcvault.com/free/): development interviews, postmortems and proceedings. Check author's role, date, whether text is firsthand or reported, applicable engine/context, and cost/access. For a paid resource, find a permitted public alternative before asking for purchase authorization.
- [Game Maker's Toolkit](https://gamemakerstoolkit.com/) — original creator explanations of level design, game production, movement and puzzle design, analytical rather than studio documentation for every subject. Follow only the linked lesson relevant to your task; verify the suggested mechanic in your own project.

## 3A. Starter source notes (selected actual written/slide passages)

These are brief, original, task-directed notes on passages inspected in the public source rather than just abstract-level leads. Where a slide deck exposes speaker notes, the relevant written notes were inspected; neither complete videos nor audio tracks were retrieved. No full transcript is embedded.

| Inspected source passage | Principle learned | Original exercise |
|---|---|---|
| [Ally Overton, visual critique slides, pp. 16–26](https://media.gdcvault.com/gdc2019/presentations/Overton_Ally_CritiqueingGameVisuals.pdf#page=16) | Effective critique starts with a defined emotional and informational purpose before judging style. Later pages name properties such as value, saturation, contrast, composition density and coherence. | Render your level or menu at intended camera, simplify to a grayscale thumbnail as a diagnostic, and identify whether the critical action or object has enough contrast; inspect the full-resolution result afterward. |
| [David Shaver, Blockmesh Guidance, starting around p. 9](https://media.gdcvault.com/gdc2018/presentations/DShaver_Invisible_Intuition_GDC2018.pdf#page=9) | Color and basic lighting can already communicate route/material in a blockout. The slides also discuss iterative layout testing and making usable architecture communicate its function. | Ask a tester to find a shelter or exit without map arrows; time and observe wrong turns, adjust the original architecture and lighting, repeat before polishing assets. |
| [Maddy Thorson, Celeste & Forgiveness](https://www.maddymakesgames.com/articles/celeste_and_forgiveness/) — sections on jumping, edge correction and moving platforms | A player's nearly-correct timing can be honored by limited grace windows; movement intent can be preserved across small obstacle and platform-state changes. | Build a movement-only fixture, use configurable timing, run recorded presses slightly before/after landing/edge and assert the chosen fairness rule. Judge actual movement with a short clip. |
| [Doug Sheahan, Spider-Man traversal, slide 139](https://media.gdcvault.com/gdc2019/presentations/Sheahan_Doug_ConcreteJungleGym.pdf#page=139) — slide and notes | Animation selection and adjustments must represent the actual motion simulation, rather than decorating it independently. | Keep character trajectory, movement state and animation transitions synchronized in your own rig. Record a stop/turn at different speeds and inspect foot contact and pose discontinuities. |
| [Marielle Fox & Colin Towle, Darkest Dungeon II, slide 14](https://media.gdcvault.com/gdc2025/Slides/fox_marielle_evolvingworldsfrom.pdf#page=14) — source slide differentiates biomes | A procedural world needs art-directed regional variation as well as a coherent overall identity. | Make two original regional silhouettes and material/palette briefs; generate a small set of plausible layouts for each, evaluate both readability and region distinctiveness. Reject repeated placements or off-style variants. |

**Do not claim to have watched these talks.** The notes come from written article text, parsed slide text and accompanying written presentation notes; visual gallery acceptance still requires the task's actual pixel review.

## 4. Read / observe / compare / implement / verify

Use this compact evidence loop before consequential visual, UI or animation changes. The coordinator owns scope and permits exact sources. A worker can use this in one short task packet:

1. **Define the target.** State game, genre, actual camera, hardware target, engine, intended player emotion, screen/task and relevant checkpoint. Examples: "inventory at 1080p while player can rapidly inspect loot", "dangerous forest path readable during rain", "walk→turn→stop".
2. **Select references.** Pick 2–3 distinct compatible source games, not a collection of random screenshots. Identify each as game capture, official screenshot, cinematic, concept, beta or synthetic. Select a reference for the same function and viewpoint plus one contrasting approach. Look at **3–5** relevant stills or one short clip before widening the search. Use author text/slide/authorized caption or a short section from 1–2 talks only as needed. Do not auto-download large video catalogs or transcript collections, bypass access, or open untrusted executable links.
3. **Study the actual evidence.** Open the screenshots and examine pixels at native size if tools can do so. If using a clip, inspect the relevant validated time interval, sampling key start/contact/transition/end frames and watching actual motion; avoid copying a music track or other protected audio. Record title/creator, URL, date accessed, observed time or page if known, source type, platform/build if known, and one original paraphrase. Never claim watched/inspected from title alone. A public abstract can suggest an experiment, but is not a verified observation of the talk or gameplay.
4. **Turn observations into an original brief.** Write 2–4 concrete properties to match in function, not appearance: e.g. "three clearly grouped player status elements, inventory focus visible, no expensive world-space widget tick when offscreen." Choose project's own palette/material/typography/layout/icons/geometry/animation and original lore. Combine distinct references to avoid clone-by-template. Do not output or import copyrighted assets, brand marks, character likenesses, unique UI layouts, extracted shaders, soundtracks or script/code from the reference.
5. **Implement a narrow slice.** Keep actual project/engine identity, inspect existing assets and native tools, make a reversible change with a scope-appropriate test.
6. **Capture and critique.** A/B same actual game camera, settings, state and resolution; record motion and input latency where relevant. Compare the intended design properties and failure modes rather than pixel matching different games. Score only observations (pass, fail, pending); explain evidence, root cause and one repair. Tests alone do not determine visual quality, and stills do not certify animations. Fix, recapture and re-review actual output.
7. **Retain and report.** Save only compact conclusions, source links, relevant local original game evidence and target hashes. Share one accepted gallery and concise owner-language checkpoint packet as the kit's checkpoint rules require. Keep rough observations internal. Do not use the reference files as your shipped gallery or game assets.

### Example reference learning card

```text
Current CP/task: game-native inventory, no combat changes
Goal: quick item inspect and comparison, readable on intended screen
Reference A: Diablo II: Resurrected technical-alpha inventory collection (version caveat)
Reference B: Path of Exile inventory collection (release/version unknown)
Secondary reading: U2 / U6; observed exact sections only if read
Observation: [record actual seen structure, complete when observed]
Transfer: original in-world material and information grouped by item decision
Test: inventory open/close; focus; item comparison; keyboard/mouse; color + text contrast
Actual captured evidence: [local original game's files/build/revision, not references]
Review: [pass/fail/pending with concrete reason]
Next: [one repair or approved next CP; preserve original design]
```

Expand the reference index only if an assigned task cannot be solved through the current route. Save new URLs and provenance, source type, observed segment, short original learning, experiment and limitations; no raw transcript/clip/image dumps, no duplicated articles, no guesswork about pixels, exact prompts or internal studio code. If source unavailable, say so. If vision cannot inspect the screenshots, ask an approved capable reviewer or mark visual acceptance pending; never bluff.

