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

Finished videos for this page are not in the showcase yet. They will be added here when a finished master is ready. Until then, this section is a placeholder: no preview clip and no stills from unfinished episodes.
