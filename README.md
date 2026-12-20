<div align="center">

# GOWTHAM.OS — The Living Ecosystem

**A 3D space portfolio by [Gowtham Kumar](https://github.com/Gowthamkumar09)**

23 projects as glowing worlds in one living ecosystem.
Drag for a full 360° view. Click any world to explore it.
Click **VYNTRIX** and its 25 AI agents orbit around it — click an agent to see what it does.

**[Live Website](https://gowthamkumar09.github.io/gowtham-os/)** ·
**[Use This Template](https://github.com/Gowthamkumar09/gowtham-os/generate)** ·
**[Author Profile](https://github.com/Gowthamkumar09)**

</div>

---

## What is this?

Most portfolios are a list. This one is a place.

Every project is a glowing wireframe planet floating in dark space, connected
by light threads to a bright core. Principal works — VYNTRIX, Nexora, RepoForge,
ApplyPilot, Opportunity Lab — are the larger worlds. The rest complete the ecosystem.

| Feature | What happens |
|---|---|
| 360° view | Drag to rotate completely around the ecosystem |
| Zoom | Scroll or pinch to fly closer |
| Click a project | Camera flies to it, dossier opens: purpose, flow, stack, links |
| Click VYNTRIX | All 25 agents appear, rotating around it on orbit rings |
| Click an agent | Panel explains that agent's job in plain language |
| Directory | Search and filter all 23 projects |
| Guided tour | Automatic flight through the principal works |

## Project structure

```text
gowtham-os/
├── index.html   Complete portfolio in one self-contained file (Three.js inlined)
├── assets/      Static assets
├── README.md    This guide
└── LICENSE      MIT License
```

No build step. No dependencies to install. Open `index.html` and it runs.

## How to create your own

### Option A — Use this template (5 minutes)

1. Click **[Use this template](https://github.com/Gowthamkumar09/gowtham-os/generate)** → **Create a new repository**
2. Name it anything, keep it **Public**, create it
3. Open `index.html` and replace the project data — names, descriptions,
   stacks, stars, links — with your own repositories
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
   VYNTRIX is special: its 25 agents orbit it as moons, colour-coded
   Think / Build / Verify / Ship; clicking an agent explains its role.
6. **Data** — Project data is baked into the page as a labelled snapshot
   (20 Dec 2026). For live data, fetch the GitHub API in your own build.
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

Three.js · Vanilla JavaScript · HTML/CSS · GitHub Pages

## License

MIT — free to use, modify, and share. See [LICENSE](LICENSE).

---

<div align="center">
<sub>ECOSYSTEM ONLINE · Built by Gowtham Kumar · Autonomous systems, shipped daily.</sub>
</div>
