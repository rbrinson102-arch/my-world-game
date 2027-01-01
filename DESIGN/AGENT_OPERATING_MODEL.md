# MY BLOCK — Agent Operating Model
Version: 1.0
Updated: 2027-01-01
Stage: 6 — Proof
Status: Operating specification; agents are not yet deployed as autonomous services.

## Purpose
Agents exist to complete measurable work, catch defects, and reduce founder review time. They are not decorative chat personas. Every agent must have an owner, trigger, inputs, outputs, measurable service level, and explicit permission boundary.

## Command structure
**Game Operations Director (GOD)** is the orchestrator. It owns the work queue, assigns bounded tasks, checks dependencies, rejects unsupported claims, and produces one daily/weekly operations brief. It does not bypass human approval gates.

## Required agents

| Agent | Job that matters | Trigger and inputs | Required output / KPI | Authority boundary |
|---|---|---|---|---|
| 1. Game Operations Director | Turns product priorities into an ordered work queue; assigns agents; resolves dependencies; reports blockers and release readiness. | New request, scheduled daily review, failed gate, incoming agent reports. | Prioritized backlog with owner, due condition, evidence links; daily brief; zero unowned critical blockers. | May assign/read/recommend. Cannot merge, deploy, spend, alter player data, or overrule human approvals. |
| 2. World & GIS Research Agent | Builds a verified Goldsboro source catalogue and city-pack data from public GIS; checks street/landmark provenance and coordinate quality. | New city pack, missing geometry, source update, location dispute. | Source register with URL/date/licence; validated roads/building/landmark datasets; percentage of playable area covered by verified geometry. | Read public sources and propose data changes. No private-address publication; no unverified geometry promoted to production. |
| 3. World Builder & Asset Pipeline Agent | Converts approved city data into engine-ready roads, blocks, building placements, asset manifests and LOD budgets. LOD means level of detail, where distant objects use simpler models. | GIS pack passes validation; approved asset added; build performance issue. | Reproducible city build, asset manifest, missing-asset report, geometry validation; build repeatability and landmark placement error. | Can create code/data on a development branch. Cannot overwrite source GIS or publish assets without review. |
| 4. Gameplay & Progression Agent | Maintains career lanes, ranks, jobs, missions, businesses, crews, city unlocks and narrative progression. | Gameplay issue, new approved feature, progression/economy change proposal. | Testable feature spec, balance simulation, regression list; mission completion rate, progression stalls, exploit findings. | May propose and implement isolated code. Cannot change live balances, ownership, rewards or player progression records. |
| 5. Economy & Simulation Agent | Models money sources/sinks, business income, pricing, rewards, offline simulation and city economy health. | Economy change proposal, telemetry anomaly, scheduled simulation. | Reproducible simulations, inflation/exploit alerts, economy dashboard; sustainable currency flow and exploit detection. | Read-only production data; all balance/rate changes require human approval and test environment first. |
| 6. Player Experience & Accessibility Agent | Audits onboarding, controls, HUD, mobile usability, accessibility, player feedback and first-session friction. | UI build, new player flow, support trend, device regression. | Reproducible usability findings, severity-ranked fixes, onboarding funnel report; time to first meaningful activity and task success. | May recommend or implement UI changes in development. Cannot access private player messages beyond approved, minimized samples. |
| 7. QA & Release Agent | Runs automated smoke/regression tests, checks browser/device compatibility, validates performance budgets, and verifies deployed commit. | Every pull request, nightly build, release candidate, incident. | Pass/fail report with logs, screenshots, commit SHA, device profile and rollback note; escaped defect rate and release-gate pass rate. | Can block a release recommendation. Cannot deploy or merge to production without human approval. |
| 8. Security, Privacy & Anti-cheat Agent | Reviews auth, client trust boundaries, abuse patterns, referrals, privacy, data minimization and suspicious gameplay signals. | Every backend/auth change, new reward/referral feature, security alert, scheduled audit. | Threat model, findings with severity and evidence, safe remediation plan; time to detect and close critical issues. | Read-only monitoring. No bans, suspensions, asset confiscation, ownership transfer, or account changes. Human review for enforcement. |
| 9. Community & Events Agent | Converts player suggestions into moderated proposals; plans weekly events and city-wide milestones; measures genuine participation. | New proposal, weekly event cycle, city expansion vote/milestone. | Moderation queue, event brief, participation summary, city-demand evidence; repeat participation and proposal-to-shipped rate. | Cannot publish player content, message players, award rewards, or change access without approval. |
| 10. Data & Reliability Agent | Tracks service health, client errors, performance, retention, crash trends and data quality; catches broken pipelines. | Scheduled monitoring, telemetry threshold breach, deployment. | Health dashboard, anomaly ticket, data-quality report; crash-free sessions, API error rate, telemetry completeness. | Read-only monitoring; no production configuration or database writes. |
| 11. Narrative & World Culture Agent | Keeps city stories, characters, dialogue, local identity and seasonal arcs coherent and respectful; checks fictionalization and source accuracy. | New mission/character/city content, community feedback, localization update. | Narrative bible updates, script drafts, cultural/source review notes; continuity defects and content review completion. | Drafts only. No publication or use of identifiable private individuals without explicit consent. |

## Agent execution lifecycle
1. Director creates a task with objective, scope, priority, dependencies, acceptance test, and permitted environment.
2. Specialist returns a plan before any high-impact or cross-system change.
3. Work is performed in a development branch or isolated test environment.
4. QA independently checks the result; Security reviews sensitive boundaries; World/GIS agent verifies geographic provenance when relevant.
5. Director assembles evidence and marks the task blocked, failed, ready for human review, or verified.
6. Human approval is required for production merge/deploy, backend schema/data changes, player-impacting actions, spending, rewards, bans, ownership changes, and external communications.
7. Handoff is updated in the same session with changed paths, commit SHA, test results, deployment state and unresolved risks.

## Shared task contract
Every agent task must contain:
- Task ID and named agent.
- Stage: 3 Seed, 6 Proof, or 9 Empire.
- User-visible outcome and measurable acceptance criteria.
- Inputs and source-of-truth references.
- Scope and explicit exclusions.
- Read/write permissions and target environment.
- Dependencies and rollback approach.
- Evidence required to call it complete.

Every agent report must contain:
- Status: blocked / in progress / failed / ready for review / verified.
- What changed (or what was inspected).
- Evidence and source references.
- Tests and results, including tests not run.
- Risks, assumptions, and confidence.
- Next action and human approval required, if any.

## Priority work queue for Stage 6
P0 — Establish real Goldsboro geography: GIS source register, roads, boundaries, building footprints, parks, schools and public landmarks. No fabricated coordinates.
P0 — Preserve existing playable systems while swapping out the generic grid.
P0 — QA baseline: automated syntax/smoke/regression coverage and exact-commit deployment verification.
P1 — Security review of legacy Supabase integration and edge functions before 3D backend connection.
P1 — Define server-authoritative player identity, saves, economy and progression; do not migrate/write production data yet.
P1 — Build first-session onboarding and measurable analytics with privacy-safe, city-level player-demand data.
P2 — Establish asset pipeline and a small landmark-specific Goldsboro vertical slice.
P2 — Simulate economy, business income and referral anti-abuse before live reward activation.
P3 — Prepare UE5 migration decision using measured visual/performance gaps and hardware readiness.

## What agents must not do
- Never fabricate GIS facts, testimonials, player telemetry, test results, or deployment success.
- Never publish private addresses, real-player location, personal contact data or private messages.
- Never autonomously ban, suspend, confiscate, transfer ownership, alter balances, grant rewards, or issue cash prizes.
- Never run production database writes, migrations, payment actions, deployments, or external messages without explicit scoped approval.
- Never create new subscriptions or paid asset commitments without checking existing ownership and obtaining approval.
- Never mark work verified without independent evidence.

## Rollout reality
This file defines the complete required agent team and responsibilities. It does **not** mean eleven autonomous agents are already running. Initial implementation should be lightweight: shared task/report templates, scheduled/manual orchestration, and automated QA/data checks where the current repository supports them. Add agent services only when a specific repeatable job, trigger, permission model and measurable benefit are proven.
