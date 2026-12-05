# 8. Video production

Short-video production runs as a set of skills plus a review pipeline: the script is approved first, then visuals, then segment-by-segment review before delivery. Related skills in the library: `expired-news-episode`, `video-material-hunt`, `video-skills-catalog`, `footage-inbox`, `dashi-animationstyle`, `xilo-opus-video`.

## Episodes with a measured master file

Durations and frame counts come from `ffprobe` on the master files.

| Episode | Format | Duration | Version |
|---|---|---|---|
| Workplace-story animation, episode 1 (a quest-style story about building a real shipping-fee calculator) | 16:9, 960x540 preview | 5 min 07.8 s, 88 shots | v2 whole-film preview (v1 was a playable storyboard) |
| Lifestyle explainer, episode 1 (medicine-expiry reminder) | vertical 1080x1920 | 2 min 45.8 s | v1.13 |
| Deep-research explainer, episode 1 (how a flip-flop carries weight) | vertical 1080x1920 | 4 min 37.8 s | v5.2 |
| Cartoon-parrot Q&A animation, episode 2 | vertical 1080x1920 | 5 min 38.4 s | master r1c |

## How the production line works

- **Scenes as code.** The episode 1 animation is a playable HTML film: scenes are HTML/JS, preview MP4s are recorded from the page, and voice drafts use a machine voice before any approved voice.
- **A fixed edit engine** builds the Q&A animations from a JSON episode file plus a per-segment cache, so a change re-renders only the segments it touches.
- **Review packs.** Materials are lined up against the voice timeline with alternates before human review. The episode 1 pack has 88 shots and 288 stills in an HTML page plus a drawing board for marking up each shot.
- **Narrow job sheets for external coding agents** (file-and-line level), working on feature branches; the episode 1 repo has 34 branches and 149 non-merge commits over 6 active days (2026-11-28 to 2026-12-04 UTC).

## Stills from the workplace-story animation

Cartoon characters only (an intern and a robot assistant). Chinese on-screen text is the film's language.

| Opening desk | Nine-step work order | "Authorization card" skill card |
|---|---|---|
| ![desk](../images/video-ep01-still-1-desk.png) | ![workflow](../images/video-ep01-still-2-workflow.png) | ![card](../images/video-ep01-still-3-authorization-card.png) |

## 29-second clip

[media/ep01-v2-preview-clip.mp4](../media/ep01-v2-preview-clip.mp4): a 29 s excerpt of the episode 1 version 2 preview (960x540, 2.1 MB). A cartoon operator at a desk hands a task to a small helper bot ("Where is the material?"), the helper sorts a product spreadsheet, and an authorization card limits what it may touch. Captions are in Chinese.

The card reads: read only the named pages, write only the named files, never change products, orders, or send messages. It is the same scope-limiting rule the agents follow in real work (see [01](01-team-and-coordination.md)).
