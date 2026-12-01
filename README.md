<p align="center"><img src="assets/banner.svg" alt="video-agent" width="100%"/></p>

> I built this agent over five months of making short videos. I use it to turn content into hits. Since July it has made 66 videos for Douyin and Xiaohongshu (the best one passed 470K plays), plus the English TikTok and AI-presenter series I run. Every rule in it comes from a cut I sent back or a weekly data review. Most are about which openings keep people watching and which visuals get a video throttled. A few are just topics that never take off, however you edit them. Give it a topic and it handles everything from the script to the post copy, following those rules.

<h3 align="center">An all-round social-media video agent for Claude Code.<br/>Give it a topic. Get back a finished video for Douyin, Xiaohongshu, TikTok or YouTube.</h3>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6E4DE2" alt="MIT"/></a>
  <a href="https://github.com/wcy4213/voiceover-motion-video/stargazers"><img src="https://img.shields.io/github/stars/wcy4213/voiceover-motion-video?style=flat&color=C7B5FA" alt="stars"/></a>
  <img src="https://img.shields.io/badge/Remotion-4.0.438-6E4DE2" alt="Remotion"/>
  <img src="https://img.shields.io/badge/Claude%20Code-skill-143CBE" alt="Claude Code skill"/>
  <img src="https://img.shields.io/badge/Veo%203.1-digital%20humans-6E4DE2" alt="Veo 3.1"/>
  <img src="https://img.shields.io/badge/shipped-66%20CN%20videos%20%2B%20TikTok%20series-2ebd85" alt="shipped"/>
</p>

<p align="center">
  <b>English</b> · <a href="README.zh-CN.md">简体中文</a> &nbsp;|&nbsp;
  <a href="#what-it-made">Showcase</a> · <a href="#quick-start">Quick start</a> · <a href="#seven-visual-skins">Skins</a> · <a href="#motionkit">Engine</a> · <a href="#3d-breakdowns">3D</a> · <a href="#ai-digital-humans--veo-31-gemini">Digital humans</a> · <a href="#knowledge-films-no-voiceover">Knowledge films</a> · <a href="agent/SKILL.md">Agent docs</a>
</p>

**video-agent** is one Claude Code agent for every kind of short video a social account runs: motion-graphics explainers, 3D hero-shot breakdowns, real-footage openings, no-voiceover knowledge films, **AI digital-human series generated with Veo 3.1 (Gemini)**, illustrated character series, product demos and brand films, in 9:16, 3:4 and 16:9, Chinese and English. It runs the whole line: topic → script → voiceover → an explicit *decision layer* (format × visual skin × technique × per-line shot grammar) → text storyboard you approve → Remotion / three.js / Veo scenes → pacing, cover-dedupe and platform-compliance QA → render → publish kit → retention-curve feedback. Since July 2026 it has shipped 66 Chinese videos on Douyin and Xiaohongshu (platform data below) plus English TikTok and YouTube Shorts series. Code is language-agnostic; the agent docs are in Chinese.

<table>
<tr>
<td width="50%"><img src="assets/demo_kfilm.gif" alt="knowledge film" width="100%"/><br/><sub><b>Knowledge film</b> · no voiceover, one-line captions are the script, cited sources, 16:9 + 9:16 from one storyboard</sub></td>
<td width="50%"><img src="assets/demo_skins.gif" alt="skin showcase" width="100%"/><br/><sub><b>Same storyboard, another skin</b> · 7 contract skins, swap one import</sub></td>
</tr>
<tr>
<td><img src="assets/demo_ui.gif" alt="UI props" width="100%"/><br/><sub><b>Acts & UI props</b> · color flood per act, cursor / toggle / chat bubble, scene shrinks into a card, mascot buddy</sub></td>
<td><img src="assets/demo_3d.gif" alt="3D" width="100%"/><br/><sub><b>3D / MG layer</b> · extruded numbers, coins, isometric data city, particles, floating cards</sub></td>
</tr>
</table>

## What you can build

- An **AI presenter series**: character sheet → Veo 3.1 seed shot → one 7 s Extend per script line, native voice, take QA by transcript + voice similarity ([`digital-human/`](digital-human/))
- A data short for **TikTok / YouTube Shorts** in English, in your brand skin, with the cut-down 16:9 version for YouTube
- A **3D breakdown** that opens on a hero shot (extruded number + logo + object) and runs as one continuous camera move
- A 60–100 s vertical hot-take explainer from a voiceover MP3 (transcribe → align → storyboard → render)
- A 2–3 min **horizontal knowledge film with no voiceover** — captions carry the script, year HUD + citation corner + reference card (the format that is exploding under Douyin's #vibe知识大赏 tag)
- The same film in 9:16 and with English captions, from the same storyboard object
- A product-style ad with UI as props (cursor, toggles, chat bubbles), a persistent mascot and per-act color floods
- Finance-native shots: growing candlesticks, split-flap counters, ring percentages, flow lines, 3D bar cities

## Quick start

```bash
git clone https://github.com/wcy4213/voiceover-motion-video.git video-agent && cd video-agent
ln -s "$(pwd)/agent" ~/.claude/skills/video-agent          # the Claude Code skill (entry: agent/SKILL.md)
pip install funasr soundfile librosa numpy pillow && brew install ffmpeg
pnpm add remotion@4.0.438 @remotion/{cli,noise,paths,shapes,transitions,motion-blur,three,light-leaks,captions,lottie}@4.0.438 three@0.185 @react-three/fiber@9 @react-three/drei@10 three-globe lottie-web
bash public/fonts/fetch_fonts.sh                              # fonts not redistributable here (see public/fonts/README.md)
```

Then, in Claude Code:

> Make a 75-second Douyin video: "The Fed cut 25 bp and the S&P fell 1.2%". Hot-take line, terminal skin.

The agent answers with a **production sheet + text storyboard** (format, skin, main technique, one visual function per spoken line, what it carries across each cut) and does not touch code until you approve.

Or render a sample straight away:

```bash
REMOTION_ENTRY_POINT=./kfilm/index.jsx npx remotion still ./kfilm/index.jsx KF-rule37 out/f.png --frame=1150
REMOTION_ENTRY_POINT=./skins/_showcase/index.jsx npx remotion still ./skins/_showcase/index.jsx Showcase-terminal out/t.png --frame=130 --gl=angle
```

## What it made

Newest first. Click a Douyin cover to open the post.

### Douyin · Xiaohongshu (Chinese, 9:16)

<table>
<tr>
<td width="25%"><a href="https://www.douyin.com/video/7712799692333108518"><img src="assets/showcase/zh_nvdagov1127.jpg" width="100%"/></a><br/><sub><b>11-27</b> · Will Washington backstop Nvidia?</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7712047595945790746"><img src="assets/showcase/zh_dell1125.jpg" width="100%"/></a><br/><sub><b>11-25</b> · PCs got pricier, so why is the PC maker losing?</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7711612992202247451"><img src="assets/showcase/zh_nflx1124.jpg" width="100%"/></a><br/><sub><b>11-24</b> · Netflix raised prices 8 times. Subscribers kept coming.</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7711321876454280490"><img src="assets/showcase/zh_bf1123.jpg" width="100%"/></a><br/><sub><b>11-23</b> · Whose pocket does $10B of Black Friday land in?</sub></td>
</tr>
<tr>
<td width="25%"><a href="https://www.douyin.com/video/7709781990454676746"><img src="assets/showcase/zh_thanks1119.jpg" width="100%"/></a><br/><sub><b>11-19</b> · Thanksgiving week: up 53 of 76 years</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7706854178546568502"><img src="assets/showcase/zh_cpi1111.jpg" width="100%"/></a><br/><sub><b>11-11</b> · CPI beat, so why did stocks fall?</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7701534428949974315"><img src="assets/showcase/zh_nvdameta1027.jpg" width="100%"/></a><br/><sub><b>10-28</b> · Nvidia puts $3B into Meta: money going in circles?</sub></td>
<td width="25%"><a href="https://www.douyin.com/video/7701173666666581289"><img src="assets/showcase/zh_memstock1026.jpg" width="100%"/></a><br/><sub><b>10-27</b> · Samsung & SK Hynix at 3× P/E: where is the floor?</sub></td>
</tr>
</table>

### TikTok (English, brand skin)

<table>
<tr>
<td width="25%"><img src="assets/showcase/tt_moderna1127.jpg" width="100%"/><br/><sub><b>11-27</b> · Moderna +649% and still −54%</sub></td>
<td width="25%"><img src="assets/showcase/tt_nuclear1126.jpg" width="100%"/><br/><sub><b>11-26</b> · Nuclear split: OKLO −83% vs CEG −38%</sub></td>
<td width="25%"><img src="assets/showcase/tt_cagr1125.jpg" width="100%"/><br/><sub><b>11-25</b> · MSFT vs NVDA: 27 years vs 6 years</sub></td>
<td width="25%"><img src="assets/showcase/tt_chatgpt1124.jpg" width="100%"/><br/><sub><b>11-24</b> · Same question, ChatGPT vs Bobby AI</sub></td>
</tr>
</table>

### AI digital humans · Veo 3.1 (Gemini)

Presenter, room and voice are all generated by Veo 3.1; the agent writes the script and chains one Extend per line, then lays data cards on top. How it is built and what each rejected cut taught us: [`digital-human/`](digital-human/README.md).

<table>
<tr>
<td width="25%"><a href="assets/digital-human/bankerdad1127.mp4"><img src="assets/digital-human/bankerdad1127.gif" width="100%"/></a><br/><sub><b>Banker Dad</b> · 11-27 · dialogue with an off-camera daughter · <a href="assets/digital-human/bankerdad1127.mp4">MP4 with sound</a></sub></td>
<td width="25%"><a href="assets/digital-human/vince1119.mp4"><img src="assets/digital-human/vince1119.gif" width="100%"/></a><br/><sub><b>Vince</b> · 11-19 · webcam explainer + data cards · <a href="assets/digital-human/vince1119.mp4">MP4 with sound</a></sub></td>
<td width="25%"><a href="assets/digital-human/walt1119.mp4"><img src="assets/digital-human/walt1119.gif" width="100%"/></a><br/><sub><b>Walt on Wall St</b> · 11-19 · street interview · <a href="assets/digital-human/walt1119.mp4">MP4 with sound</a></sub></td>
<td width="25%"><a href="assets/digital-human/whatif1029.mp4"><img src="assets/digital-human/whatif1029.gif" width="100%"/></a><br/><sub><b>What If</b> · 10-29 · backtest host · <a href="assets/digital-human/whatif1029.mp4">MP4 with sound</a></sub></td>
</tr>
</table>

### Numbers

<p align="center"><img src="assets/dashboard.png" alt="dashboard" width="100%"/></p>

Creator-dashboard snapshot as of 2026-11-29 (plays are back-end plays, not the public counter). Same account, same pipeline: the **education line out-pulls the hot-take line 8×** in median Douyin plays (8,035 vs 996). The videos that blew up all share "one counter-intuitive number + a historical pattern"; Xiaohongshu only rewards "a page worth saving". From October the openings moved to 3D hero shots (12 videos, median 1,762) and real footage (6 videos, median 764). Neither caught the September notebook skin (11 videos, median 11,949), but that batch was almost all education topics, so the gap is more about topic than look. The full table (every video, newest first, links and per-platform numbers) is in the [Chinese README](README.zh-CN.md#66-支成片) and [`assets/videos.json`](assets/videos.json).

### Knowledge films (no voiceover)

<table><tr>
<td><img src="assets/kfilm/37%25法则_封面_1920x1080.jpg" width="100%"/><br/><sub><b>The 37% rule</b> — how many companies to look at before you decide (optimal stopping, Flood 1949 → Chow et al. 1964)</sub></td>
<td><img src="assets/kfilm/幸存者偏差_封面_1920x1080.jpg" width="100%"/><br/><sub><b>Survivorship bias</b> — funds on the leaderboard are the planes that came back (Wald 1943, SPIVA 2024: 33% of funds survive 20 years)</sub></td>
<td><img src="assets/kfilm/利率的形状_封面_1920x1080.jpg" width="100%"/><br/><sub><b>The shape of interest rates</b> — 1694 → 2026 in nine stations (Bank of England 8% → Volcker 20% → 0 → 3.75–4%)</sub></td>
</tr></table>

Each is **~60 caption lines + 15 scene objects**, no scene code. The `kfilm/` engine renders a 1920×1080 and a 1080×1920 composition from one storyboard:

```js
export default {
  id: 'rule37', title: '37% 法则', tone: 'brown', duration: 158,
  acts: [12, 30, 56, 84, 118, 140],                 // act boundaries → gold-line wipes
  bobby: {at: 22.5, hold: 90},                      // brand callout inside the first 30 s
  captions: [{at: 0.3, text: '【37%】，也算出了：你该看到第几家'}, …],   // 【】 = gold keyword
  scenes: [
    {at: 0,  dur: 4.5, type: 'poster', props: {big: '37%', line1: '看多少家公司，才该下手', date: '2026 · 10 · 09'}},
    {at: 19, dur: 11,  type: 'doc',    props: {heading: '1949 · PRINCETON', lines: ['Merrill Flood…', {t: 'n / e ≈ 37%', big: true}]}, hud: {year: '1949'}, cite: 'Flood 1949 · Lindley 1961'},
    {at: 30, dur: 14,  type: 'curve',  props: {fn: 'xlnx', peakX: 1 / Math.E, peakText: '36.8% = 1/e'}},
    …
  ],
};
```

<p align="center"><img src="assets/kfilm/survivor_sheet.jpg" alt="survivorship contact sheet" width="100%"/></p>

## 3D breakdowns

Since late October every Chinese research video opens on a 3D hero shot and then runs as **one continuous camera move through real 3D props**. I switched to this after telling the agent the 2D cards' motion looked too simple.

<table>
<tr>
<td width="33%"><img src="assets/3d/memstock1026.gif" width="100%"/><br/><sub><b>Samsung & SK Hynix at 3× P/E</b> · chips stacked into a building, camera pushes in</sub></td>
<td width="33%"><img src="assets/3d/antipo1027.gif" width="100%"/><br/><sub><b>Anthropic S-1</b> · the filing as a book, loss = 5× revenue on the cover</sub></td>
<td width="33%"><img src="assets/3d/nasdaq1103.gif" width="100%"/><br/><sub><b>Nasdaq −10%</b> · AI blocks pile up and tip the seesaw</sub></td>
</tr>
</table>

<table>
<tr>
<td width="16%"><img src="assets/3d/boj1110.jpg" width="100%"/><br/><sub>11-10 · BOJ hike</sub></td>
<td width="16%"><img src="assets/3d/hedge1106.jpg" width="100%"/><br/><sub>11-06 · Where funds hid</sub></td>
<td width="16%"><img src="assets/3d/midterm1105.jpg" width="100%"/><br/><sub>11-05 · Midterm losers</sub></td>
<td width="16%"><img src="assets/3d/mrvl1103.jpg" width="100%"/><br/><sub>11-03 · Marvell deal</sub></td>
<td width="16%"><img src="assets/3d/orcl1029.jpg" width="100%"/><br/><sub>10-29 · Oracle $30B promise</sub></td>
<td width="16%"><img src="assets/3d/msft1028.jpg" width="100%"/><br/><sub>10-28 · Microsoft preview</sub></td>
</tr>
</table>

How it is built ([`motionkit/three/kit3d.jsx`](motionkit/three/kit3d.jsx), doctrine in [`agent/pipelines/motion/three-motion.md`](agent/pipelines/motion/three-motion.md#5-一镜到底-3d-拆解片2026-10-28-起)):

- **Frame 0 is the hero shot and the cover**: 3D subject + extruded hard number + company logo, complete on the first frame. Motion starts on frame 1.
- **One keyframed camera** (`camFromKeys`): lin / ease / whip segments; a whip only uses the last 12 frames of its segment so it never sweeps an empty table, and blur follows camera speed.
- **Deterministic**: everything is a function of the frame number. No `useFrame`, clocks or unseeded random, so every render is identical.
- **2D labels follow 3D objects** through `project()`. Chinese inside the 3D scene comes only from a heavy-weight subset font (digits, 亿, 万, %, $); every other line stays a 2D label.
- **Textures load outside the canvas** and the canvas waits two animation frames before the first capture; skip either and frame 0 renders blank.
- White studio look: transparent canvas, shadow catcher, room-environment reflections. Shake is rationed to real turning points, and the brand account later dropped it altogether.

12 of these (white-studio version) went out between 10-27 and 11-10; median 1,762 Douyin plays, best 16K (Samsung & SK Hynix).

## How it works

<p align="center"><img src="assets/pipeline.svg" alt="pipeline" width="100%"/></p>

- **Decision engine** (`agent/decide.md`): tag the content on 8 axes (intent, timeliness, abstraction, data shape, protagonist, footage, mood, platform) → pick a **format** (23, `agent/craft/formats.md`) × a **skin** (rotated against a ledger so consecutive videos never look alike) × a **main technique** (footage / data-viz / MG / 3D / stickers / screen-rec / AI-gen). Every spoken line gets a **visual function** (identify, hit-the-number, show-change, compare, mechanism, follow-the-money, turn, …) that maps to a shot grammar; every cut must name the element it carries across.
- **Step 4 is a hard gate**: the text storyboard is approved before a line of code.
- **QA that runs on the render**, not on taste: `pace_check` (visual events per 10 s, static stretches), `cover_diff` (pHash + palette + 4×4 layout fingerprint against every past cover — it catches the exact pair that got throttled, similarity 1.000), an art-direction scorecard run by a clean-context subagent, and after publishing `retention_curve` splits the drop-off into *hook leak / cliff / slide* and names what was on screen at each cliff.

## Seven visual skins

<p align="center"><img src="assets/skins_7.jpg" alt="7 skins" width="100%"/></p>

Every `skins/<id>/kit.jsx` exports the same 14 components (`Backdrop · Enter · Headline · Hero · Label · Delta · Mark · Stamp · Panel · Photo · DateMark · ChapterMark · Wipe · Disclaimer`); `skins/_showcase` renders one 3-beat storyboard through each. Terminal · Swiss grid · Liquid glass · Neo-brutal · UI-motion · Museum (dark gold, for knowledge films) · Black dot-grid · Analyst notebook.

<p align="center"><img src="assets/skins_overview.jpg" alt="one storyboard, four skins" width="100%"/></p>

## motionkit

<p align="center"><img src="assets/3d_mg_overview.jpg" alt="3D and MG" width="100%"/></p>
<p align="center"><img src="assets/ui_motion_overview.jpg" alt="acts, UI props, buddy" width="100%"/></p>

| | |
|---|---|
| Camera · seams · acts | `Camera / Punch / Parallax` · `Shot` (cut-the-curve / zoom-through / pull) · `LeakAt` light leak · `ColorFlood` per-act background · `Carry` shared element across scenes · `NestZoom` scene-becomes-a-card |
| MG · finance · UI | `Morph · Burst · Ring · FlowLine · KineticWords · LiquidReveal · Lottie` · `Candles` · `SplitFlap` · `Cursor · SelectionBox · Toggle · ChatBubble · StickerPill · OrbitRing` · `BobbyBuddy` |
| 3D · sound · type | `Number3D · Coin3D · IsoCity3D · Particles3D · Card3D · Bars3D · Globe3D` (render with `--gl=angle`) · `SfxTrack` + 7 procedurally synthesized SFX (zero-license) · `type.js`: 19 display fonts, 8 pairings, an ads-safe set |

Every module has a renderable demo under `motionkit/demo-*`. Everything is frame-deterministic (`useCurrentFrame` only — Remotion renders frames in parallel and out of order).

## Why this instead of…

| | video-agent | remotion-dev/skills | HyperFrames | OpenMontage |
|---|---|---|---|---|
| What it is | end-to-end agent + engine for one account's content line | official Remotion API best practices | HTML/GSAP → video framework with agent skills | agentic production system over AI video providers |
| Decides *what the video should look like* | yes — format × skin × technique × per-line shot grammar, rotated against a ledger | no (API guidance) | house style per FRAME.md | pipeline templates |
| Ships skins + components | 7 skins, 40+ components, 3D, SFX | — | 180 registry blocks | — |
| QA on the rendered file | pacing, cover dedupe, retention curve | — | lint / check | quality gates |
| Platform compliance baked in | CN platforms (no trading demos, no fake celebrities, no money visuals) + ad-review rules | — | — | — |
| Evidence | 66 shipped videos with platform metrics in-repo | — | showcase | showcase |
| License | MIT | Remotion license | Apache-2.0 | AGPL-3.0 |

We use `remotion-dev/skills` ourselves (pinned to the commit matching Remotion 4.0.438) and borrowed motion doctrine from HyperFrames, motionmaxxing, video-shotcraft and LottieFiles — credited below. This repo is the layer above them: *which* video to make and *how to judge the result*.

## Try these prompts

```text
把这条口播做成 1084×884 的动效视频，黑底点阵皮肤，去气口 1.3         # voiceover MP3 → motion video
写一条《基金榜单上的幸存者偏差》横屏知识短片，无口播，museum 皮肤      # knowledge film from a topic
换个没用过的风格                                                       # rotate skin against the ledger
这条为什么完播低？                                                     # retention_curve + pace_check diagnosis
审一下这三帧的画面                                                     # art-direction scorecard
```

## A note from the author

This started as one skill that turned an MP3 into a motion-graphics video. Eighteen weeks and 66 Chinese videos later (plus the English TikTok and digital-human series) the hard part was never the rendering — it was deciding what each video should be, keeping consecutive videos from looking the same, and finding out *from the data* what actually held viewers. Everything in `agent/` is the written-down version of those arguments: rules carry the date they were learned. The repository is the public version of a live production line, so some internal files (the dated rejection log, script corpora, vendor docs, licensed fonts) are not distributed; `agent/rules/requirements.md` explains what is missing and why.

## Repository

```
agent/        Claude Code skill — SKILL.md entry · decide.md · craft/ (formats · retention · art-direction · skins · fonts-license) · pipelines/ · script/ · scripts/
motionkit/    shared components + demos          skins/      7 contract skins + _showcase
kfilm/        knowledge-film engine + 3 films    public/     OFL fonts · synthesized SFX · brand logos
digital-human/ Veo 3.1 seed shot · Extend chain · take QA · same-room voice mix
template/     minimal standalone Remotion project (v1 example)       assets/   README images · covers · videos.json
```

## Changelog

| | | |
|---|---|---|
| **v5** | 2026-10-09 | one agent, decision engine, 23 formats, retention & art-direction handbooks, 7 skins, type system with per-font license audit, 3D / MG / SFX / acts / UI props, pacing + cover-dedupe + retention QA, beat grid, `kfilm` knowledge-film engine with 3 films, two Douyin benchmarks (585 + 245 videos) |
| v4 | 09-02 | dot-grid & notebook skins, motionkit, burned-in captions, layout linter, live-footage opening template |
| v3 | 07-24 | first-frame anti-homogenization spec (after being throttled), B-roll pipeline with copyright red lines |
| v2 | 07-22 | transition hierarchy, caption safe zone, text limits, overshoot cap, executive-quote component |
| v1 | 07-21 | transcribe → storyboard → approve → Remotion → stills → render; first video |

## Community

Issues and Discussions are open. If you ship something with it, open a Discussion with the link — the showcase in the next version will be built from those.

<p align="center"><a href="https://star-history.com/#wcy4213/voiceover-motion-video&Date"><img src="https://api.star-history.com/svg?repos=wcy4213/voiceover-motion-video&type=Date" alt="Star History" width="60%"/></a></p>

<sub>**License** — code and docs MIT. Only SIL OFL fonts are redistributed; the rest download from their official pages via `public/fonts/fetch_fonts.sh` (per-font audit in `agent/craft/fonts-license.md`). SFX are procedurally generated. Remotion requires a Company License for for-profit teams above 3 people — check your status. Example content is market commentary / investor education for demonstration only and is not investment advice.<br/>
**Credits** — built end-to-end with [Claude Code](https://claude.com/claude-code) · [FunASR / SenseVoice](https://github.com/modelscope/FunASR) · [Remotion](https://remotion.dev) · [three.js](https://threejs.org) · [librosa](https://librosa.org) · motion doctrine: [remotion-dev/skills](https://github.com/remotion-dev/skills) · [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) · [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) · [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) · [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) · [vibe-motion/skills](https://github.com/vibe-motion/skills)</sub>
