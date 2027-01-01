# MY BLOCK — Master Game Direction
Version: 1.0
Updated: 2027-01-01
Status: Active production direction
Stage: 6 — Proof
Primary repository: rbrinson102-arch/my-world-game
Current playable prototype: 3d/index.html
Published prototype: https://rbrinson102-arch.github.io/my-world-game/3d/

## 1. Product definition

MY BLOCK is a persistent, multiplayer, open-world life, career, organization, and empire-building game. Players create a character, choose how they make their way in the world, build a reputation, form relationships and organizations, own and operate businesses, compete for influence, and expand into new cities.

Goldsboro, North Carolina is the first city and the proving ground. It is not the whole game and the game is not about its founder. The long-term product is a worldwide network of detailed, distinct, playable cities.

Core promise: Build your life. Earn your name. Grow your world.

## 2. World launch direction

- First city: Goldsboro, North Carolina.
- Opening location: Franklin Street corridor. This is a starting location, not a recreation of any private residence.
- Goldsboro scope: represent the whole city, not just the founder's former neighborhood. Include the east side, Central Heights, Luther Drive, Webtown where verified, downtown, and other distinct areas.
- Local accuracy: streets, intersections, roads, neighborhoods, public schools, colleges, parks, civic buildings, cultural destinations, transportation, and notable landmarks must be sourced and placed from reliable public information.
- Never place a private home or expose a private person's address. A user-provided address may be used privately as a geographic reference, but must not be published or reproduced as a player destination.
- School campuses are public-world landmarks and appropriate community/event spaces. Do not depict real students or expose private school information.
- Do not use fictional street grids or generic signs as substitutes for verified geography. Prototype placeholders must be clearly labelled internally and removed as accurate map data arrives.

## 3. Expansion model

The world expands in layers:
1. Goldsboro — full first-city proof.
2. Regional cities — prioritize based on player demand, data availability, and production feasibility.
3. United States — nationwide city catalogue.
4. International cities — worldwide expansion with local language, culture, architecture, transport, and activities.

Do not hard-code city-specific gameplay into the core game. Each city should be a data-driven city pack with:
- city identity and metadata;
- coordinate reference and playable boundaries;
- road and pedestrian network;
- neighborhoods/districts;
- public landmarks, schools, parks, and civic destinations;
- building and prop asset references;
- local transport and traffic rules;
- local activities, missions, events, and economy tuning;
- language/localization data;
- source attribution, source date, licence, and confidence/verification status.

Player cash, career progression, character, crew identity, and eligible inventory should travel between cities. Turf and city-specific ownership remain local to the relevant city. Define this consistently in server-side rules.

## 4. Player loop

The core loop is:
Explore → meet people → take opportunities → complete work → earn money and reputation → improve skills and equipment → build a business or organization → compete and cooperate → establish influence → unlock new cities.

Players should be able to pursue different legitimate and fictional career paths. Do not force every player into one crime path. Give meaningful progression to business owners, workers, performers, public-service roles, law enforcement, investigators, entrepreneurs, and fictional criminal organizations.

## 5. Original game systems to preserve and evolve

The original My Block v6.0 design document establishes these systems:
- multiple career lanes with six-rank ladders and separate leaderboards;
- gangs, mafia families, cartels, and syndicates with distinct organizational structures;
- jobs, contracts, recruiting, crews, and organization progression;
- homes, businesses, fronts, blocks, city ownership, and territory;
- player-versus-player and offline defence interactions;
- weekly rotating events and a weekly city crown;
- information/intel, alliances, rivalries, and betrayal mechanics;
- wanted/heat, police response, federal investigations, jail, lawyers, bail, escape, and witness-protection story mechanics;
- chapter-based narrative followed by seasons of six episodes with a new rival;
- city travel, with each city having its own players and turf while player cash, rank, and crew travel;
- shared live city, player communication, cloud saves, leaderboard, and real-player lawyers.

The current 3D prototype already has a subset: third-person movement, vehicles, character customization, local persistence, courier jobs, respect/ranks, businesses/income, police pursuit/search, weather, mobile controls, and performance diagnostics. Preserve working systems during the visual and world rebuild.

Design correction: the game is broader than organized crime. Provide diverse, optional paths and strong non-criminal gameplay. Crime systems should remain fictional, abstracted, and consequence-driven. Avoid real-world operational instructions. Remove or redesign sexual exploitation, coercive dating, doxxing, real-person stalking, and sale of real players' live location. Intel mechanics must use fictional in-game information and consent-safe abstractions.

## 6. Progression and city unlocks

The original concept says a city boss who holds six blocks or five houses can open the next city for everyone. Keep the spirit of collective city progression, but do not let one player permanently gate a region or lock new players out.

Recommended rule:
- personal travel unlock: player completes local introduction and reputation milestones;
- city-wide expansion unlock: community milestone, event, or chapter completion;
- organization influence affects opportunities and local control, not whether other players can access the game;
- new players always receive a protected onboarding route;
- city unlock conditions and rewards are server-authoritative and transparent.

## 7. Referral and player-demand system

- Give each player a unique referral code/link.
- Count a referral only after a new account completes onboarding and meaningful gameplay, with a later return/session verification.
- Reward both players with non-cash in-game cosmetics, progression items, or clearly capped boosts.
- Detect self-referrals, duplicate accounts, automation, and reward farming.
- Keep a referral ledger and clear dispute process.
- No cash prizes until anti-cheat, eligibility, promotion terms, and legal review are complete.

Collect optional city-level player origin (city/region/country only). Do not request exact home addresses. Build a demand dashboard using active players, city requests, referrals, engagement, and community proposals. Use demand as one input, balanced with map-data quality, cultural review, production cost, and server performance.

## 8. Living world and operations

Build a shared-world foundation before attempting massive simultaneous real-time multiplayer:
- shared city state, player identity, saves, businesses, crews, territory, events, and leaderboards;
- server-side validation for money, ownership, scores, rewards, and progression;
- scheduled/offline simulation for businesses, city events, and NPC/world state;
- capped offline income and idempotent jobs (repeat-safe jobs);
- analytics for onboarding completion, first mission, return rates, session length, mission completion, referral quality, crash/performance, and reports.

Use a central Game Operations Director with specialist agents:
- World Manager;
- Economy Manager;
- Player Experience Manager;
- QA/Release Agent;
- Security/Anti-cheat Monitor;
- Community and Events Manager.

Agents may monitor, test, summarize, and recommend. They must not independently ban players, confiscate assets, transfer ownership, change balances, or award cash prizes. Human review is required for consequential actions.

## 9. Visual target and art direction

Target: grounded, cinematic, high-fidelity third-person open world. Avoid low-poly/blocky characters, repetitive boxes, generic city grids, and fake landmark signs.

Quality priorities:
1. accurate road and block geometry;
2. distinctive city silhouettes and recognizable landmark architecture;
3. realistic human proportions, skin/hair/clothing materials, animation, locomotion, and facial performance;
4. believable vehicles, traffic, pedestrians, storefronts, homes, street furniture, trees, signage, and lighting;
5. interiors and interactive spaces;
6. audio identity, ambient life, weather, and day/night;
7. strong mobile performance and scalable PC/console fidelity.

A cinematic reference image is an art-direction target, not evidence that the game already renders those features.

## 10. Technology strategy

- Keep the existing Three.js 3D prototype playable while replacing placeholder world data and validating core loops.
- Establish a clean, engine-independent city data format and asset catalogue.
- Use official/public GIS and properly licensed sources for roads, building footprints, and public landmarks. Record attribution and source date.
- Use Blender for asset preparation and optimization where appropriate.
- Move to Unreal Engine 5 for the high-end production vertical slice when the real city pipeline and gameplay requirements are proven and adequate hardware is available.
- Do not migrate blindly or discard working systems.
- Keep player data and existing backend records intact. Inspect backend read-only until a specific database change is explicitly authorized.
- Do not introduce subscriptions or paid assets without checking existing ownership and free alternatives.

## 11. Production gates

A feature is not complete because code was written. It is complete only when it passes:
- syntax/build validation;
- desktop and mobile smoke tests;
- regression tests for saves, movement, missions, vehicles, collision, police, and UI;
- performance checks on target devices;
- accessibility and privacy review where relevant;
- deployment verification against the exact commit;
- documented known limitations and rollback path.

Goldsboro first-city acceptance gate:
- road geometry and street labels sourced from verified GIS;
- opening Franklin Street corridor correctly placed and walkable;
- citywide neighborhoods and major roads represented;
- public schools, parks, civic and cultural landmarks catalogued and placed;
- recognizable buildings are asset-specific, not generic signboards;
- no private residences or sensitive personal location data published;
- player onboarding, first mission, progression, and saves work;
- representative mobile and desktop performance measured.

## 12. Known current-state facts (2027-01-01)

- Repository: rbrinson102-arch/my-world-game.
- Active 3D entry: 3d/index.html.
- Three.js 0.160.0, GLTFLoader pipeline, helper loadWorldAsset(url, options).
- The 3D page currently builds an artificial 260 x 260 grid with repeated procedural buildings. It has a first-pass Goldsboro identity layer of street blades and civic markers, but not actual Goldsboro GIS geometry.
- The 3D page does not currently connect to Supabase. The root/legacy game has separate backend integration.
- Existing systems include local persistence, player movement, vehicles, missions, courier contracts, business upgrades/income, police AI, pedestrians, traffic, weather toggle, responsive controls, radar, and F3 diagnostics.
- Latest known commit at this handoff: eecfbc07fe2be2ff996d1677e7bcd171e308fa8f.
- GitHub Pages Actions for eecfbc0 completed successfully on 2027-01-01.
- Current public prototype: https://rbrinson102-arch.github.io/my-world-game/3d/?v=eecfbc0
- The prototype is not production-ready and the current world is still generic. Do not claim the visual target or geographic accuracy has been achieved.

## 13. Next work, in order

1. Acquire and inspect official Goldsboro GIS street centerlines, building footprints, city boundary, parks, schools, and public landmarks.
2. Convert GIS data into a compact, versioned city pack with coordinate transforms and source attribution.
3. Replace the artificial street grid with actual street geometry while preserving collision, movement, traffic, mission and save behavior.
4. Rebuild the Franklin Street opening corridor and surrounding blocks from verified geometry and reference imagery; then expand across Goldsboro.
5. Replace generic building masses with a mixed asset system: landmark-specific hero buildings, varied procedural infill, homes, shops, schools, and civic architecture.
6. Build a Goldsboro school/landmark catalogue and verify every location before placement.
7. Add city-data tooling so future regions can be added without changing core gameplay code.
8. Audit the existing backend and authentication/security before connecting the 3D client.
9. Build server-authoritative referral, player-demand, shared-world and analytics systems.
10. Prepare the Unreal Engine 5 vertical slice after the data and gameplay foundation is proven.

## 14. Astra handoff protocol

Astra should:
- read this file and the original My Block v6.0 source before proposing changes;
- inspect the current repository and latest commit rather than relying on this snapshot;
- verify current deployment and backend state;
- preserve working mechanics and player data;
- distinguish verified facts, assumptions, and proposals;
- implement the smallest testable vertical slice;
- report changed files, commit SHA, tests, deployment status, and unresolved risks;
- never claim a feature or visual improvement is complete without evidence.
