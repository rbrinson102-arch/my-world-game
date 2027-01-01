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



## 15. Handoff maintenance and source reconciliation (2027-01-01)

### Mandatory handoff rule
Every MY BLOCK change, decision, feature, system, asset pipeline, data source, test result, known issue, or deferred item must be recorded in this master handoff in the same work session. Update the relevant section and the change log below before finishing a development pass. If a change affects implementation, record repository path and commit SHA. If it affects the live build, record the exact deployment run and result. Never rely on chat history alone as the project record.

### Source files inspected
- Library source: My Block.md, v6.0, 17+ fictional game concept. This is the primary original game-design source currently found in the Library, not a PDF.
- The original source confirms: multiple career lanes and six-rank ladders; gangs, mafia families, cartels and syndicates; jobs and contracts; block and house ownership; online/offline player conflict; weekly themed events and weekly crown; intel, alliances and rivalries; witness-protection and city unlock story; heat, police/SWAT, jail, player lawyers, bail and escape; police career; chapter then six-episode seasons; city travel where cash, rank and crew travel but city turf is local; shared live city, cloud saves, leaderboards and communication.
- The same source contains sensitive or unsafe real-player tracking/date-location sale mechanics. These must not be implemented as real-world location disclosure. Recast as fictional, consent-safe in-game intel. Keep the game fictional and avoid reproducing real gang identities or encouraging real-world harm. Use fictional organizations and abstract game systems.
- Visual reference found: My Block: Neon Downtown Mission.png / cinematic MY BLOCK screenshot concept. It specifies a realistic third-person night city, wet reflective streets, neon/practical lighting, detailed player clothing, traffic, pedestrians, bus stop, helicopter, distant skyline, arena, HUD, minimap and phone. This is a visual reference, not proof of current gameplay quality. It also contains a much larger skyline than Goldsboro; use it for visual fidelity and UI language, not as a literal Goldsboro geography reference.

### PDF inventory check
A Library-wide PDF inventory was checked on 2027-01-01. The visible PDF inventory contained: ancient_near_eastern_myths_chat_summary.pdf (duplicate copies), stage9-brain.pdf, Quantum_Demand_Dispatch_Platform_Strategy.pdf, United_Minority_Coin_UMC_Visual_Concept.pdf, NC_Community_Support_Business_Partner_Overview.pdf, Quantum_AI_Hair_Business_Growth_Plan_Raleigh.pdf, Quantum_AI_Command_Center_What_The_Machine_Does.pdf, Quantum_Demand_Capital_Sales_Pitch_Draft.pdf, and Crypto_Due_Diligence_Questionnaire.pdf. No MY BLOCK-specific PDF appeared in that inventory. The original MY BLOCK design source was found as My Block.md; the cinematic MY BLOCK reference was found as a PNG. This is an inventory of files visible in the current ChatGPT Library, not proof that every file ever uploaded to Claude is present here. If a MY BLOCK PDF exists only in Claude or an unindexed export, it has not yet been reconciled.

### Integration/access boundary
ChatGPT currently exposes connector tools for GitHub, Supabase, Lovable, Airtable, Granola, Stripe, Automations, and Files. Availability of a tool does not prove it is connected to the same account, workspace, project, credentials, or resources that were connected in Claude. Confirm each provider/account/project before relying on it. The MY BLOCK GitHub repository is accessible. Supabase project access is available through the current connector, but the correct game project must be identified before any write. No database/player data, payments, external accounts, or production services are changed without explicit scoped approval. Claude's connected services, browser sessions, secrets, local files, and account permissions do not automatically transfer to ChatGPT.

### Change log
- 2027-01-01 — Created master direction and Astra handoff; commit afcb165.
- 2027-01-01 — Added reusable city-pack JSON Schema and initial Goldsboro research record; commits f1be225, d9dc2ef.
- 2027-01-01 — Updated README to link the master design and explain current prototype limitations; commit 0993f2d.
- 2027-01-01 — Reconciled Library MY BLOCK source and cinematic reference; added mandatory handoff update rule and integration/PDF inventory boundary in this section.

### Astra continuation checklist
1. Read this master document and My Block.md original v6.0 source before making design changes.
2. Inspect all MY BLOCK-related files in Library and repository. Search for other game documents, PDFs, screenshots, recordings, exports and prior build specifications; add each relevant source to this section with its role and status.
3. Do not claim all Claude uploads or integrations are present until file and account inventories prove it.
4. Keep the handoff synchronized with every code/data/design change and record commit, tests, deployment result, and open risks.


## 16. Agent operating model (2027-01-01)

The required MY BLOCK team and execution rules are defined in [DESIGN/AGENT_OPERATING_MODEL.md](AGENT_OPERATING_MODEL.md). The team consists of a Game Operations Director plus ten specialists: World & GIS Research; World Builder & Asset Pipeline; Gameplay & Progression; Economy & Simulation; Player Experience & Accessibility; QA & Release; Security, Privacy & Anti-cheat; Community & Events; Data & Reliability; and Narrative & World Culture.

These are defined roles and operating contracts, not a claim that eleven autonomous services are already deployed. Start with a lightweight task queue, report templates, and repeatable automated checks. Activate an agent workflow only when its trigger, inputs, permissions, outputs, and KPI are implemented and tested.

All agents are read-only against production by default. Human approval is required for production merges/deploys, database writes/migrations, player-impacting enforcement, balance/ownership/reward changes, spending, and external communications. The QA agent can block release readiness; it cannot deploy. The Security agent can flag abuse; it cannot punish players.

### Agent rollout order
1. Director + shared task contract.
2. GIS Research + World Builder, because verified Goldsboro geography is the largest current world-quality blocker.
3. QA & Release, to establish evidence-based acceptance gates.
4. Security/Privacy + Data/Reliability before backend connection.
5. Gameplay/Progression + Economy/Simulation.
6. Player Experience + Community/Events + Narrative/World Culture.

### Change log addition
- 2027-01-01 — Added the MY BLOCK agent operating model with eleven defined roles, measurable responsibilities, task/report contracts, Stage 6 priority queue, and explicit human approval boundaries. Agent services are specified but not yet deployed. Agent model commit: cb696ea05b84e38d39995105224c8e46e9a4bcfb.


## 17. Goldsboro GIS source discovery (2027-01-01)

Created [world/GOLDSBORO_GIS_SOURCE_REGISTER.md](../world/GOLDSBORO_GIS_SOURCE_REGISTER.md). Official City of Goldsboro ArcGIS REST services have been identified for city street centerlines, county street context, Wayne County building footprints, municipal boundaries, historic district, ETJ, parks/recreation and Powell Bill streets.

Verified technical facts:
- City street centerlines are polylines with city-limits scope, WKID 2264 / 102719, and useful street/road fields including STNAME, TYPEROAD, SPEED, ONE_WAY, LANE and pavement width.
- Building footprints are available as polygons for Wayne County, in WKID 2264, with potential building type/story/height attributes.
- Energov exposes historic district, ETJ, building footprint and municipal boundary layers.
- The official GIS uses feet in the projected coordinate system. Convert only through a validated transformation; do not treat raw GIS feet as game meters.
- Sources: https://gis.goldsboronc.gov/arcgis/rest/services/Street_Centerline_City_Limits/FeatureServer/0 ; https://gis.goldsboronc.gov/arcgis/rest/services/Building_Footprints/FeatureServer/0 ; https://gis.goldsboronc.gov/arcgis/rest/services/Energov/Energov_Map/FeatureServer ; https://gis.goldsboronc.gov/arcgis/rest/services

This is source discovery, not geometry integration. No roads/buildings have yet been extracted into the city pack. Licensing/attribution, feature extraction, topology validation, city-boundary clipping and neighborhood verification remain open. Web source refs from this work: turn267517view0, turn267517view1, turn342483search2, turn342483search4, turn342483search10.

### Current GitHub verification
- Agent operating model file commit: cb696ea05b84e38d39995105224c8e46e9a4bcfb.
- Master handoff update commit: deff2b05c72248abb9192af930b1bee26de0b5ea.
- GIS source register commit: 51043ea33d6799417e8212c0cb332f2a5d1f9743.
- A GitHub Actions push-run lookup for the master handoff commit returned no workflow runs. Deployment for these documentation-only commits is therefore not verified. The previously verified game deployment remains the eecfbc0 build; do not claim these commits were deployed.


## 18. GIS extraction tooling (2027-01-01)

Added a read-only ArcGIS extraction utility:
- `tools/gis/import_arcgis.py` — downloads the official city-limits street centerline and county building-footprint layers as paginated WGS84 GeoJSON; records layer metadata, feature counts, duplicate object IDs, empty geometries and invalid longitude/latitude ranges.
- `tools/gis/README.md` — documents requirements, commands, outputs, acceptance checks and data-handling restrictions.
- Default local outputs: `world/data/goldsboro-nc/roads.geojson`, `buildings.geojson`, and `manifest.json`. These raw extracts are not committed by default and must undergo licence/attribution review.
- The road layer uses its actual object ID field; the building layer uses its own object ID field. Pagination continues in bounded pages until a short/empty page is returned.
- Both layers request output spatial reference EPSG:4326. This is longitude/latitude, not game meters. A later converter must project to a documented local metric coordinate system.
- Building service coverage is county-wide. Raw building data must be clipped to a reviewed municipal boundary before use.
- No address point or parcel records are requested. Private residences must not become game destinations.

### Validation status and limitation
The importer is committed but has not been executed against the live GIS service in this environment. No downloaded geometry, feature count, or successful end-to-end import is claimed. Python runtime/network validation and source redistribution/licence review remain required. The importer is a first extraction stage, not a city-pack converter.

### Change log addition
- 2027-01-01 — Added GIS importer, usage guide, WGS84 coordinate-range checks and README links. Commits: 78d643c (initial), 5ce14bc (pagination/object ID fix), 2b80f1e (coordinate validation), 12c4995 (guide), and the subsequent README/handoff commits.


## 19. Automated QA baseline (2027-01-01)

Added GitHub Actions workflow `.github/workflows/validate.yml`:
- Runs on pushes to main, pull requests to main, and manual dispatch.
- Compiles the GIS importer with Python 3.11.
- Checks syntax of the city-pack schema and current Goldsboro city-pack JSON.
- Validates the Goldsboro city pack against JSON Schema Draft 2020-12 with format checks.
- Uses read-only repository permissions.
- This is a data/tooling baseline only. It does not test browser gameplay, mobile controls, saves, vehicles, police, network behavior, performance or deployment.

The workflow has been committed but its first run result is not yet confirmed. Do not report the QA agent as fully operational until the workflow run succeeds and gameplay regression automation is added.

### Change log addition
- 2027-01-01 — Added GitHub Actions validation baseline for GIS importer syntax and city-pack schema/data validation. Workflow commit: d5db52d503952e6c34fcd9c13aec0daf5b4c7fbc. Importer cleanup commit recorded in GitHub history.


## 20. GIS importer unit-test coverage (2027-01-01)

Added offline tests at `tests/test_gis_importer.py` for:
- ArcGIS offset pagination across a full page and a final short page;
- duplicate object ID reporting;
- invalid latitude and malformed coordinate detection;
- rejection of an unexpected geometry type.

Hardened coordinate validation in `tools/gis/import_arcgis.py`: longitude and latitude must both be numeric, finite, and within WGS84 bounds. This prevents malformed coordinate pairs from raising an unhandled type error or passing validation.

Updated `.github/workflows/validate.yml` to run the offline unittest suite. Tests use mocked ArcGIS responses and do not call or modify the live GIS service.

### Evidence and status
- Importer hardening commit: f102a57f8b425bfa20a6e244bba805a73fecded3.
- Unit-test file commit: 372ef71429e5c814a6d2501d1acf9762032c8e65.
- CI workflow update commit: 70d0e6e6a2ef0513ad9c98cee4fed0ae37cf6886.
- CI execution result: pending; do not claim these new tests passed until the workflow run for the new commit is checked.
- Live GIS extraction, boundary clipping, coordinate transformation, and game integration remain pending.


### CI correction (2027-01-01)
The first workflow revision that added unit tests failed before creating any job because the inserted YAML step contained literal escaped newline characters. The workflow file has now been corrected to use separate YAML lines. Fix commit: de1f0af95e0df9c40a390a92dfbb4db91693eb54. The corrected run is pending verification; do not mark the new test suite green until a completed successful run is confirmed.


## 21. Official municipal boundary and parks sources added (2027-01-01)

Verified official GIS metadata:
- Municipal boundary polygon layer: `https://gis.goldsboronc.gov/arcgis/rest/services/Municipal_Boundaries/FeatureServer/0`; fields include NAME, MUNITYP, MUNIAREA, LOCALFIPS, LASTUPDATE, OBJECTID; spatial reference WKID 2264, units feet. It includes multiple municipal features; the Goldsboro feature must be selected by attribute and checked before clipping. Source evidence: City GIS REST metadata.
- City parks polygon layer: `https://gis.goldsboronc.gov/arcgis/rest/services/Parks/FeatureServer/0`; display field PARK_NAME; polygon geometry; WKID 2264, units feet. Source evidence: City GIS REST metadata.

Importer now includes `city_boundary` and `parks` layers in the default extraction set alongside roads and buildings. This only adds read-only download capability. It does not run the extraction, select the Goldsboro polygon, clip buildings, transform coordinates, or change the city pack.

Commits:
- Importer layer expansion: 7953bbf59733f920bd963acd0648a6e570a55fd5
- GIS guide update: 0c72bbd90aa1e84da72fe87364775139c6388bbf

Risks/next checks:
- Query municipal boundary attributes and select only the Goldsboro city feature; do not assume the service contains a single polygon.
- Clip county building footprints to the selected boundary using a geometry library in a reproducible processing step.
- Convert WKID 2264 feet to a documented local metric frame. Keep the game origin anchored to a verified public landmark or boundary-derived origin, never a private residence.
- Confirm attribution/licensing and geometry validity before committing derived assets.
- CI should confirm importer tests remain green; no real GIS download has been executed in this environment.


## 22. Mobile rendering failure identified and fallback behavior corrected (2027-01-01)

User-provided iPhone screenshot shows a flat generic city and a toast reading "Mobile compatibility mode enabled." Inspection of `3d/index.html` confirms this screen is generated by a Canvas 2D fallback, not the intended Three.js 3D renderer. The page previously invoked that fallback after a 5-second startup timeout, and 1.2 seconds after tapping Enter the City.

Changed mobile startup behavior:
- Removed the silent visual downgrade by overriding the fallback entry point with a diagnostic panel.
- Extended startup timeout to 15 seconds to reduce false fallback on slower mobile module/network initialization.
- If Three.js fails, the user now sees the reason rather than an inaccurate 2D substitute.
- Desktop behavior and gameplay systems are unchanged by this patch.

Commit: a52d941d654fe949702ac335d3926c52d6e62edd

Verification status:
- Source change committed; CI result pending.
- Must test on actual iPhone Safari and Surface browser.
- This patch does not itself fix any underlying Three.js startup error. It exposes it so the actual cause can be fixed.
- It does not improve procedural city art or provide real Goldsboro geometry; those remain separate visual/world-quality tasks.


## 23. iPhone 3D startup temporal-dead-zone defect identified and fixed (2027-01-01)

User supplied iPhone screenshots showing the diagnostic error: `ReferenceError: Cannot access uninitialized variable.`

Root cause confirmed by source-order inspection in `3d/index.html`:
- The procedural building construction loop uses `lampMetal` for balcony rails, fire escapes and other facade details.
- The `lampMetal` / `lampGlow` material declaration was below that construction loop.
- ES module lexical bindings are in the temporal dead zone until initialized, so the scene threw a ReferenceError before the 3D renderer could finish startup.
- The mobile compatibility fallback had hidden this underlying startup defect.

Fix:
- Moved the `lampMetal` and `lampGlow` declaration above the building construction loop, immediately after the base window material declaration.
- No gameplay logic, player data, save format, or production backend changed.

Commit: `1693440a1d7184d76941753d4d2bcb419b4255e3`.

Verification still required:
- Confirm automated workflow result for this commit.
- Confirm GitHub Pages deployment completed.
- Confirm actual iPhone 3D startup and gameplay. Do not call the issue resolved until the live page has been tested.
- Visual world remains procedural and generic pending verified Goldsboro GIS integration and asset rebuild.

Stage: 6 — Proof.
