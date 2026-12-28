<div align="center">

# Gowtham Github Portfolio — Technical Spheres

**A 3D space portfolio by [Gowtham Kumar](https://github.com/Gowthamkumar09)**

51 projects as glowing worlds — every public repository, active and archived.
Technical wireframe spheres clustered around a glowing profile core. Drag to orbit, scroll to zoom, click any sphere to inspect it.
Click **VYNTHERYX** and its 25 AI agents orbit around it — click an agent to see what it does.
VYNTHERYX is self-improving: a self-improve engine proposes its own features,
an ML patch predictor learns from every patch attempt, and Muse Glimmer 1.5
judges patches before guardrails + tests decide (updated 2026-12-26).

## VYNTHERYX in depth

The flagship world is an autonomous AI software-engineering organisation:
**25 specialist agents** (Research, Architect, Backend, Frontend, Security,
Testing, Python, Java, C/C++, Database, DevOps and more) run a daily loop
on GitHub Actions — so it works even when my laptop and phone are off.

**Daily flow:** open issues queue security-first, global discovery fills
leftover slots, and 2 of 10 slots are reserved for VYNTHERYX proposing
features for itself through a quality gate. Codebase memory recalls
similar past failures, one core agent advises, a smart router picks the
model inside a free-first provider fallback (Groq → Gemini → OpenRouter
free → …), then guardrails, a security scanner, the Glimmer judge and
agent debate + voting (with a security veto) review the patch. Auto
tests plus the full suite (**159/159 API tests + 26 agent suites**)
decide: verified patches commit, failures get one repair retry with the
real error fed back, and anything unfinished is named honestly in the
daily report. Generated apps become their own repositories only through
a quality gate — real tests, README claims matching code, runnable
example, LICENSE — and dedupe stops near-duplicate repos.

**Advanced pack (2026-12-26):** agent debate + voting · codebase
memory/RAG with failure recall · self-healing CI diagnosis · auto test
generation · security scanner (secrets/deps/unsafe patterns) · PR
reviewer agent (drafts only) · Mission Control (goal → plan → tasks) ·
multi-repo health manager · smart provider router · release-manager
drafts. The ML patch predictor (gradient boosting + logistic ensemble,
hashed embeddings) is logging every attempt and trains only at 200+
real attempts — not trained yet, labelled honestly. The live site is a
public read-only view; every control stays behind the operator token.
**Next-level pack (2026-12-26, 19 advanced features total):** multi-round
agent debate with dissent + security veto · sandbox execution · visual QA
across mobile/tablet/desktop · dependency upgrade bot with rollback
contract · issue auto-triage drafts · observability dashboard · fine-tune
pipeline (not trained yet) · MCP plugins with scoped permissions ·
demo/social draft generator (approval-gated). First external contribution
— PR #12, manifest validation by @ashishdhillon — merged 2026-12-26.
Full depth:
[VYNTHERYX README](https://github.com/Gowthamkumar09/VYNTHERYX).

**[Live Website](https://gowthamkumar09.github.io/gowtham-os/)** ·
**[Use This Template](https://github.com/Gowthamkumar09/gowtham-os/generate)** ·
**[Author Profile](https://github.com/Gowthamkumar09)**

</div>

---

## What is this?

Most portfolios are a list. This one is a place.

Every project is a glowing wireframe planet floating in dark space, connected
by light threads to a bright core. Principal works — VYNTHERYX, CampusMuleGuard, Nexora, RepoForge,
ApplyPilot, Opportunity Lab — are the larger worlds. The rest complete the ecosystem.

Archived repositories stay in the ecosystem as smaller, dim spheres orbiting
their current version, labelled **"Archived — old version"** with a link to the
replacement (e.g. resume-agent → ApplyPilot, VYNTHERYX agent repos → VYNTHERYX).
This ecosystem auto-syncs daily at 07:00 IST: new repos become new worlds,
archived repos are kept and marked, only deleted repos leave.

| Feature | What happens |
|---|---|
| 360° view | Drag to rotate completely around the ecosystem |
| Zoom | Scroll or pinch to fly closer |
| Click a project | Camera flies to it, dossier opens: purpose, flow, stack, links |
| Click VYNTHERYX | All 25 agents appear, rotating around it on orbit rings |
| Click an agent | Panel explains that agent's job in plain language |
| Directory | Every repository: principal, active, archived old versions, 25 agents |
| Guided tour | Automatic flight through the principal works |
| Filters | All / Active / Archived / VYNTHERYX-made / RepoForge-made / Heroes |
| Generator orbit | RepoForge-made repos orbit RepoForge; opening a generated repo shows “Made by RepoForge” / “Made by VYNTHERYX” in its heading |
| Old → new lines | Glowing line from each archived old version to its current version |
| Live stats HUD | Repo counts, stars, contributions snapshot, last sync date |
| Timeline | Play repositories appearing by creation date |
| Language colours | Sphere + band coloured by primary language |
| Recruiter mode | Only the 6 principal works |
| Search | Repos, languages, tech, "archived" (press /) |

## Project structure

```text
gowtham-os/
├── index.html            Complete portfolio (Technical Spheres, Three.js via CDN)
├── assets/               Static assets
├── scripts/update_repos.py  Daily auto-sync from the GitHub API
├── .github/workflows/    Scheduled sync (07:00 IST daily)
├── README.md             This guide
└── LICENSE               MIT License
```

No build step. No dependencies to install. Open `index.html` and it runs.

## How to create your own

### Option A — Use this template (5 minutes)

1. Click **[Use this template](https://github.com/Gowthamkumar09/gowtham-os/generate)** → **Create a new repository**
2. Name it anything, keep it **Public**, create it
3. Open `scripts/update_repos.py`, set `USER` to your GitHub username, and
   replace the curated project data in `index.html` — names, descriptions,
   stacks, links — with your own principal works. New active repos are then
   added automatically by the daily sync; archived repos are kept and marked “Archived — old version”.
4. Go to **Settings → Pages** → Source: **Deploy from a branch** →
   Branch: `main`, folder: `/ (root)` → **Save**
5. Wait about a minute. Your site is live at
   `https://<your-username>.github.io/<repo-name>/`

### Option B — Run it locally first

```bash
git clone https://github.com/Gowthamkumar09/gowtham-os.git
cd gowtham-os
npx serve .
```

Then open the local address it prints. Edit, refresh, repeat.

### Option C — Build from scratch

The recipe, if you want to understand every layer:

1. **Scene** — Three.js. One wireframe sphere per project: latitude/longitude
   grid, glowing core, soft atmosphere shell, tilted orbit ring with a satellite.
2. **Layout** — Projects scattered at varied depth and size; principal works
   larger and nearer; a bright core at the centre.
3. **Connections** — Thin lines from the core to every project, with light
   pulses travelling along them.
4. **Camera** — Full 360° drag orbit with smooth inertia, vertical tilt,
   pinch/scroll zoom. Labels always face you and stay readable.
5. **Interaction** — Click a project: camera flies to it, dossier opens.
   VYNTHERYX is special: its 25 agents orbit it as moons, colour-coded
   Think / Build / Verify / Ship; clicking an agent explains its role.
6. **Data** — Curated project dossiers are baked into the page; a GitHub
   Actions sync (`scripts/update_repos.py`, daily 07:00 IST) adds new active
   repos as worlds (archived kept, marked old version), preserves generator (RepoForge/VYNTHERYX-made) fields, and refreshes stars and dates.
7. **Ship** — One self-contained `index.html` on GitHub Pages.

## Show it on your GitHub profile

### Pin the repository

Profile → **Customize your pins** → tick this repo and your best projects
(maximum 6) → **Save**. It now appears on your profile overview.

### Professional profile README with animated preview

GitHub cannot embed a live interactive website inside a profile — no profile
can. The professional standard is an animated preview that links to the live site:

1. Create a public repository named exactly your **username**
   (for example `Gowthamkumar09/Gowthamkumar09`).
   GitHub recognises it as your special profile repository.
2. Add a `README.md`: your name, title, selected work, stack.
3. Record your portfolio, convert a short clip to GIF:

```bash
ffmpeg -ss 2 -t 8 -i recording.mp4 \
  -vf "fps=8,scale=720:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=96[p];[s1][p]paletteuse=dither=bayer" \
  assets/ecosystem.gif
```

4. Embed it, linked to your live site:

```markdown
<a href="https://<your-username>.github.io/<repo-name>/">
  <img src="assets/ecosystem.gif" alt="Portfolio preview" width="100%">
</a>
```

5. Commit. The animated preview now displays on your profile overview,
   and one click opens the live experience.

## Make it a template for others

Repository **Settings → General → Template repository** → tick the box.
Anyone can then click **Use this template** and create their own ecosystem.

## Technology

Three.js · Vanilla JavaScript · HTML/CSS · Python · GitHub Actions · GitHub Pages

## License

MIT — free to use, modify, and share. See [LICENSE](LICENSE).

---

<div align="center">
<sub>ECOSYSTEM ONLINE · Built by Gowtham Kumar · Autonomous systems, shipped daily.</sub>
</div>

## All repositories (auto-synced daily)

<!-- REPOS:START -->
| Repo | Language | Status | Stars | Updated |
|---|---|---|---:|---|
| [Nexora-control-with-ai-bot](https://github.com/Gowthamkumar09/Nexora-control-with-ai-bot) | Python | Active | 3 | 2026-12-18 |
| [opportunity-lab](https://github.com/Gowthamkumar09/opportunity-lab) | HTML | Active | 0 | 2026-10-18 |
| [ApplyPilot](https://github.com/Gowthamkumar09/ApplyPilot) | Python | Active | 3 | 2026-12-18 |
| [Bug_Bot](https://github.com/Gowthamkumar09/Bug_Bot) | Python | Active | 0 | 2026-12-17 |
| [spark-http-mesh](https://github.com/Gowthamkumar09/spark-http-mesh) | JavaScript | Active · Made by RepoForge | 0 | 2026-12-18 |
| [repoforge](https://github.com/Gowthamkumar09/repoforge) | JavaScript | Active · Made by RepoForge | 1 | 2026-12-19 |
| [expense-pulse-manager](https://github.com/Gowthamkumar09/expense-pulse-manager) | JavaScript | Active · Made by RepoForge | 0 | 2026-12-18 |
| [VYNTHERYX](https://github.com/Gowthamkumar09/VYNTHERYX) | TypeScript | Active | 0 | 2026-12-24 |
| [nexus-multi-agent-watch](https://github.com/Gowthamkumar09/nexus-multi-agent-watch) | JavaScript | Active · Made by RepoForge | 0 | 2026-12-19 |
| [COLLEGE_COMPLAINTS_BOX](https://github.com/Gowthamkumar09/COLLEGE_COMPLAINTS_BOX) | JavaScript | Active | 0 | 2026-12-20 |
| [gowtham-os](https://github.com/Gowthamkumar09/gowtham-os) | HTML | Active | 0 | 2026-12-20 |
| [Gowthamkumar09](https://github.com/Gowthamkumar09/Gowthamkumar09) | Python | Active | 0 | 2026-12-20 |
| [darc-edge-video-accelerator](https://github.com/Gowthamkumar09/darc-edge-video-accelerator) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-20 |
| [spaced-recall-academy](https://github.com/Gowthamkumar09/spaced-recall-academy) | JavaScript | Active · Made by RepoForge | 0 | 2026-12-21 |
| [CampusMuleGuard](https://github.com/Gowthamkumar09/CampusMuleGuard) | Java | Active | 0 | 2026-12-21 |
| [solo-sdk](https://github.com/Gowthamkumar09/solo-sdk) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-24 |
| [aurorua-toolkit](https://github.com/Gowthamkumar09/aurorua-toolkit) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-22 |
| [fleet-asset-registry](https://github.com/Gowthamkumar09/fleet-asset-registry) | JavaScript | Active · Made by RepoForge | 0 | 2026-12-22 |
| [repeatmem-scope-aware-retrieval](https://github.com/Gowthamkumar09/repeatmem-scope-aware-retrieval) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-22 |
| [stridekv-sdk](https://github.com/Gowthamkumar09/stridekv-sdk) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-22 |
| [stridekv-python-sdk](https://github.com/Gowthamkumar09/stridekv-python-sdk) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-22 |
| [build-your-own-x](https://github.com/Gowthamkumar09/build-your-own-x) | — | Active | 0 | 2026-12-23 |
| [demographic-bias-t2i-evaluator](https://github.com/Gowthamkumar09/demographic-bias-t2i-evaluator) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-23 |
| [Python](https://github.com/Gowthamkumar09/Python) | — | Active | 0 | 2026-12-23 |
| [public-apis](https://github.com/Gowthamkumar09/public-apis) | — | Active | 0 | 2026-12-23 |
| [demographic-bias-auditor](https://github.com/Gowthamkumar09/demographic-bias-auditor) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-23 |
| [free-programming-books](https://github.com/Gowthamkumar09/free-programming-books) | — | Active | 1 | 2026-12-23 |
| [websitebench-devtool](https://github.com/Gowthamkumar09/websitebench-devtool) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-24 |
| [ai-decision-explainability-sdk](https://github.com/Gowthamkumar09/ai-decision-explainability-sdk) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-25 |
| [worldshop-scene-editing](https://github.com/Gowthamkumar09/worldshop-scene-editing) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-26 |
| [mo-gepa-prompt-refinement](https://github.com/Gowthamkumar09/mo-gepa-prompt-refinement) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-26 |
| [worldshop-realtime-editor](https://github.com/Gowthamkumar09/worldshop-realtime-editor) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-26 |
| [vyntheryx-agent-tournament](https://github.com/Gowthamkumar09/vyntheryx-agent-tournament) | JavaScript | Active | 0 | 2026-12-27 |
| [edgecase-ehr-diagnostic-tool](https://github.com/Gowthamkumar09/edgecase-ehr-diagnostic-tool) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-27 |
| [large-deletion-scanner](https://github.com/Gowthamkumar09/large-deletion-scanner) | Python | Active · Made by VYNTHERYX | 0 | 2026-12-27 |
| [laptop-control-and-tracking-system](https://github.com/Gowthamkumar09/laptop-control-and-tracking-system) | Python | Archived — old version | 3 | 2026-12-21 |
| [opportunity-lab-itch-feed](https://github.com/Gowthamkumar09/opportunity-lab-itch-feed) | HTML | Archived — old version | 0 | 2026-12-21 |
| [resume-agent](https://github.com/Gowthamkumar09/resume-agent) | Python | Archived — old version | 3 | 2026-12-21 |
| [nexus-multi-agent-cli](https://github.com/Gowthamkumar09/nexus-multi-agent-cli) | JavaScript | Archived — old version · Made by RepoForge | 0 | 2026-12-21 |
| [ai-resume-architect](https://github.com/Gowthamkumar09/ai-resume-architect) | JavaScript | Archived — old version · Made by RepoForge | 0 | 2026-12-21 |
| [VYNTRIX-Research-Agent](https://github.com/Gowthamkumar09/VYNTRIX-Research-Agent) | JavaScript | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-19 |
| [VYNTRIX-Software-Architect](https://github.com/Gowthamkumar09/VYNTRIX-Software-Architect) | JavaScript | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-19 |
| [VYNTRIX-Frontend-Agent](https://github.com/Gowthamkumar09/VYNTRIX-Frontend-Agent) | JavaScript | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-19 |
| [VYNTRIX-Backend-Agent](https://github.com/Gowthamkumar09/VYNTRIX-Backend-Agent) | JavaScript | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-19 |
| [VYNTRIX-Database-Agent](https://github.com/Gowthamkumar09/VYNTRIX-Database-Agent) | JavaScript | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-19 |
| [VYNTRIX-Testing-Agent](https://github.com/Gowthamkumar09/VYNTRIX-Testing-Agent) | JavaScript | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-19 |
| [VYNTRIX-Debugging-Agent](https://github.com/Gowthamkumar09/VYNTRIX-Debugging-Agent) | JavaScript | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-19 |
| [VYNTRIX-Documentation-Agent](https://github.com/Gowthamkumar09/VYNTRIX-Documentation-Agent) | JavaScript | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-19 |
| [accelerating-video-world-models-edge-darc](https://github.com/Gowthamkumar09/accelerating-video-world-models-edge-darc) | Python | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-21 |
| [solo-self-supervised-on-policy-rl](https://github.com/Gowthamkumar09/solo-self-supervised-on-policy-rl) | Python | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-21 |
| [solo-self-supervised-onpolicy-rl](https://github.com/Gowthamkumar09/solo-self-supervised-onpolicy-rl) | Python | Archived — old version · Made by VYNTHERYX | 0 | 2026-12-22 |
<!-- REPOS:END -->
