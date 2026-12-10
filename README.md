# Demo & Instructional Video Director

**FREE AI agent skill for producing accurate, polished demos, tutorials, walkthroughs and educational videos.** Created by Cambridge Jenkins IV.

Create videos for your own software, physical product, game, educational subject or existing footage. No paid AI video generator is required.

## Get started

1. Download the repository as a ZIP using **Code → Download ZIP**, or clone it.
2. Give the complete folder to a skills-capable AI agent. Ask it to install the skill from `SKILL.md` using its supported installation process. For agents without skills support, provide the folder and ask the agent to follow `SKILL.md`.
3. Provide your source code, app URL, recordings, diagrams, script or brief.
4. Ask the agent to run preflight, plan the video, obtain approvals where needed and render.

Example prompt:

> Use the Demo & Instructional Video Director skill to create a 60-second landscape tutorial from my app source. Show real interactions, synchronize animated hand-drawn highlights with the narration, and deliver a reviewed MP4 plus editable project files.

## What is included

| File or folder | Purpose |
| --- | --- |
| `SKILL.md` | Core workflow and safeguards |
| `references/` | Planning, capture, GSAP/HyperFrames rendering, audio and QA |
| `assets/` | Original seekable HTML annotation scene and sample storyboard |
| `scripts/` | Python preflight, voice-only mux and FFmpeg decode checks |
| `agents/` | Optional agent metadata |

## Sample videos: THE WEEDS UNIVERSITY

See the original production method in action in **THE WEEDS UNIVERSITY**, Cambridge Jenkins IV's collection of 56 instructional and demonstration videos for his restaurant simulation game, THE WEEDS.

**[Watch the complete sample video collection on Google Drive](https://drive.google.com/drive/folders/16Wh3Aas80n44YH8SorXXObaKceDVonwP)**

Use these videos as visual references for:

- Real application and gameplay capture.
- Narration synchronized with on-screen actions.
- Animated hand-drawn outlines and highlights that direct attention to specific interface elements.
- Focused instructional sequences, pacing, framing and readable presentation.

These are production examples, not required dependencies or templates that every video must imitate. The skill is application-agnostic and can be adapted to other software, products, educational topics and formats. The linked videos are externally hosted and are not included under this repository's MIT license.

## Tools and costs

- HTML, CSS, JavaScript and SVG: composition and annotations.
- GSAP: timed motion and highlights.
- HyperFrames: HTML-to-video workflow (install separately).
- Playwright: real browser capture (install separately).
- FFmpeg and ffprobe: encoding and technical review.
- ElevenLabs: optional narration; usage may cost money. Existing authorized narration or captions can be used instead.

Start with `python3 scripts/preflight.py`. Follow the rendering reference for the current HyperFrames installation and CLI. The generic HTML starter is not itself a complete HyperFrames project.

## Validation

The skill structure and FFmpeg mux/decode utilities passed an initial local smoke test. End-to-end HyperFrames rendering, GSAP integration, and installation on every agent platform have not been independently verified. Always review actual encoded frames and complete audio before publishing.

No private project assets, accounts, recordings, API keys or paid-service access are bundled. Third-party tools are governed by their respective licenses and terms.

## License

MIT — applies to original files in this repository, not third-party software or others' content.
