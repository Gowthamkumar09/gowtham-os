# GOWTHAM.OS — The Living Ecosystem

3D space portfolio of **Gowtham Kumar**: 23 projects as glowing wireframe worlds
orbiting a mint core. Touch **VYNTRIX** and its 25 agents rotate around it;
touch any agent to read what it does. Full 360° drag view, pinch/scroll zoom.

**Live:** https://gowthamkumar09.github.io/gowtham-os/

## Structure

```text
gowtham-os/
├── index.html          # complete portfolio (Three.js inlined, self-contained)
├── assets/             # static assets
├── README.md
└── LICENSE
```

## Run locally

Open `index.html` in a browser, or:

```bash
npx serve .
```

## Use as template

Click **Use this template** on GitHub, replace the project data in `index.html`
with your own repositories, and enable GitHub Pages (Settings → Pages → main).

Data snapshot: 20 Dec 2026, 23 public repositories of Gowthamkumar09.

## How to create it

### 1. Use this template (fastest)

1. Click **Use this template** → **Create a new repository**
2. Name it anything (e.g. `my-os`), keep it **Public**
3. Edit `index.html`: replace the project data (names, descriptions, stacks, stars, links) with your own repositories
4. Settings → Pages → Source: **Deploy from a branch** → `main` / `(root)` → Save
5. Your portfolio is live at `https://<username>.github.io/<repo>/`

### 2. Pin it on your GitHub profile

1. Go to your profile → **Customize your pins**
2. Tick this repository (plus your best 5 projects, max 6) → Save

### 3. Professional profile README (animated preview on your overview)

GitHub cannot embed a live interactive website in a profile, so profiles use an
animated GIF preview that links to the live site:

1. Create a new public repository named exactly your **username**
   (e.g. `Gowthamkumar09/Gowthamkumar09`) — GitHub marks it as a special profile repository
2. Add a `README.md` with your name, title, selected work, and stack
3. Record your portfolio, convert a short clip to GIF, and embed it:

```bash
ffmpeg -ss 2 -t 8 -i recording.mp4 \
  -vf "fps=8,scale=720:-1:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=96[p];[s1][p]paletteuse=dither=bayer" \
  assets/ecosystem.gif
```

```markdown
<a href="https://<username>.github.io/<repo>/">
  <img src="assets/ecosystem.gif" alt="Portfolio preview" width="100%">
</a>
```

4. Commit — it now displays on your profile overview, one click opens the live web

### 4. Build your own from scratch

- **Scene:** Three.js — wireframe sphere per project (lat/long grid, glowing core,
  atmosphere shell), tilted orbit rings with satellites, central core orb
- **Layout:** projects scattered at varied depth/size, principal works larger,
  thin connection lines from core to every project with travelling pulses
- **Camera:** full 360° drag orbit with inertia, tilt, pinch/scroll zoom
- **Interaction:** click a project to fly to it and open its dossier;
  VYNTRIX reveals its 25 agents orbiting it, click an agent for its role
- **Data:** bake a labelled snapshot of your GitHub repositories into the page,
  or fetch live from the GitHub API in your own server-side build
- **Ship:** single self-contained `index.html`, GitHub Pages, template + pin
