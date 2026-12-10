---
name: create-demo-instructional-videos
description: Plan, capture, animate, narrate, render, revise and quality-check accurate software demos, tutorials, walkthroughs, explainers, game instructions, physical-product demonstrations and educational videos using HTML, SVG, GSAP, HyperFrames, Playwright, FFmpeg and optional ElevenLabs narration. Use for source-to-video, screen recordings, scripted visual tutorials, annotated interface demos and reusable multi-format video production.
---

# Demo & Instructional Video Director

Produce truthful, readable, reproducible videos from approved source material. Use the simplest reliable pipeline; no paid generative video is required. Treat the intended audience, learning outcome and verified visual evidence as more important than flashy animation.

## Production sequence

1. Determine task stage: analysis, concept, script, production, revision or review. Honor explicit pauses and approvals. Inspect supplied assets, accessible app or footage first. Ask only for unresolved material choices (audience, instructional goal, duration, format, narration, budget, brand, CTA and output). Disclose external-service costs before spending; never assume access to a voice or API.
2. Run `python3 scripts/preflight.py`. Read [production workflow](references/workflow.md). Select real capture, user-provided recording, original HTML illustration or a clearly labeled authorized mockup. Never fabricate live product behavior or copy a third-party interface exactly. For software use actual UI actions and verify the outcome; for physical procedures use validated footage or clearly labeled diagrams and verify safety.
3. Write a source-backed brief, script, scene timeline and action/annotation list. Approve them when required; don't ask twice for approval already given. Prefer one teaching objective per beat. Use exact product names, factual claims and requested language.
4. Read [narration and audio](references/audio.md). Generate or reuse an approved voice track; respect exact pronunciation and expression tags. Measure the complete master and fit visuals to its actual phrases. Do not cut phonemes, change speed or add audio beds without request.
5. Read [capture and choreography](references/capture.md) and [HTML, GSAP and HyperFrames](references/rendering.md). Use live DOM bounds or measured footage coordinates for animated hand-drawn circles, outlines, arrows, pointers and callouts. Synchronize reveal with the relevant spoken phrase and actual action. Reframe each target for legibility; maintain context.
6. Build a deterministic timeline with one clock in seconds or frames. Preview actual keyframes and action states. Render using HyperFrames for HTML compositions when available, or Playwright frame capture and FFmpeg; use FFmpeg directly for existing footage. Inspect dependency versions and current CLI help rather than assuming compatibility.
7. Use `scripts/mux.py` for the narration-only final assembly when appropriate. Extend the visuals if narration is longer; never silently truncate. Use exact requested resolution and aspect ratio, independently reframing variants rather than stretching or cropping blindly.
8. Read [release and revision](references/release.md). Inspect encoded frames and full video/audio if available; run `scripts/verify.py`. Fix observed issues before delivering. Report what was actually reviewed, including any inability to hear or watch continuous playback.
9. Deliver MP4, captions if requested, and editable source package with brief, script, shot manifest, timing cues, capture evidence, assets/licenses, render commands and QA notes. Exclude credentials, personal data, temp files, proprietary source without authorization, and rejected renders.

## Resources

- [Workflow and storyboard](references/workflow.md): intake, formats, factual grounding, examples, cost controls.
- [Capture and annotations](references/capture.md): real UI, footage, camera and hand-drawn markers.
- [HTML/GSAP/HyperFrames rendering](references/rendering.md): deterministic timeline, frame capture and encoding.
- [Audio](references/audio.md): ElevenLabs, supplied audio, captions and sample integrity.
- [Release](references/release.md): verification and revision checklist.
- `assets/scene.html`: original, generic self-contained SVG annotation scene with seekable timeline and optional GSAP.
- `assets/storyboard.json`: example cue manifest.
- `scripts/preflight.py`, `scripts/mux.py`, `scripts/verify.py`: local free utilities; run with --help where applicable.

Do not claim a video has been rendered merely because an HTML preview exists. A skill is a workflow, not a hosted renderer or free ElevenLabs subscription.
