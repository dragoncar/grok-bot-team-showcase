# 8. Video production

Short-video production runs as a set of skills plus a review pipeline: the script is approved first, then visuals, then segment-by-segment review before delivery. Related skills in the library include material hunting, a footage inbox, a skills catalog, and two animation/render styles.

## Episodes with a measured master file

Durations and frame counts come from `ffprobe` on the master files. One workplace-story animation is still unfinished, so it is not shown here.

| Episode | Format | Duration | Version |
|---|---|---|---|
| Lifestyle explainer, episode 1 (a medicine-expiry reminder) | vertical 1080×1920 | 2 min 45.8 s | v1.13 |
| Deep-research explainer, episode 1 (how a flip-flop carries weight) | vertical 1080×1920 | 4 min 37.8 s | v5.2 |
| Cartoon-parrot Q&A animation, episode 2 | vertical 1080×1920 | 5 min 38.4 s | master r1c |

## How the production line works

- **A review pipeline** with a desktop approval tool (see the open-source roadmap). Materials are lined up against the voice timeline, with alternates, before human review. An authorization card limits what an assistant may touch: read only the named pages, write only the named files, never change products or orders, and never send messages. That is the same scope-limiting rule the agents follow in real work (see [01](01-team-and-coordination.md)).
- **A fixed edit engine** builds some of the Q&A animations from a JSON episode file plus a per-segment cache, so a change re-renders only the segments it touches.
- **Narrow job sheets** go to external coding agents (file-and-line level) on feature branches.

## Finished-film samples

**Deep-dive episode 1 (load-bearing structure of flip-flops), finished master, 60 s excerpt.**

This is the only clean finished excerpt in the showcase. Other finished episodes contain personal details and are not shown. A workplace-story animation is still unfinished and is also not shown.

- **Title:** How a Flip-Flop Carries a Person's Weight
- **Clip:** [media/flipflop-structure-clip.mp4](../media/flipflop-structure-clip.mp4) — 60.000 s, 1080×1920, about 15.3 MB. An ffmpeg cut of 173.00–233.00 s from the approved v5.2 finished master (the master itself is 277.800 s / 4 min 37.80 s).
- **Dates:** the finished-master copy last modified 2026-11-25 14:11 UTC (06:11 PT); published 2026-12-04 04:00 PT.
- **Tools and pipeline:** a code-driven “motion-whiteboard” vertical explainer, produced by the video-producer agent. This excerpt is the four-station research block: hook → 01 overview → 02 structure → 03 teardown → start of 04 comparison. Burned-in captions follow the approved 2026-11-24 oral script for that block. The research-block voice on the approved master follows that script’s rule: cloned-voice delivery, not sped up in post. The exact TTS vendor used in the v5.2 master was not independently verified in this pass; the renderer binary was not re-opened.
