# 7. Character animation

A short cartoon series with three pet characters (cartoon characters only): **Juzi**, a salmon-crested cockatoo; **Abu**, a cream Labrador; and **Jiubao**, a merle Border Collie. About ten episodes of roughly three minutes each are planned, to be cut into 15–60 second posts.

**Finished episodes so far: none.** What exists is a production pipeline, reusable character clips, and pilot samples. A full-episode pilot of “When?” was started on 2026-11-25 and **paused after scene 1** the same day (later scenes were not started; empty-room plates did not stay consistent across camera angles).

## Early pilot sample (work in progress)

[media/when-time-scene1-sample.mp4](../media/when-time-scene1-sample.mp4): a **6-second** scene-1 sample (1280×720, 24 fps). **Early pilot sample, work in progress, minor off-model details.** Chinese subtitles are burned in. The two spoken lines, with an English translation:

- 橘子：今天爸爸给我梳毛了。 — Juzi: “Dad combed my feathers today.”
- 阿布：什么时候？ — Abu: “When?”

![Scene 1 establishing still](../images/animation-when-scene1-establishing.jpg)

## Character stills

| Three characters | Two characters |
|---|---|
| ![three](../images/animation-three-characters.jpg) | ![two](../images/animation-two-characters.jpg) |

## Current pipeline (in use since 2026-11-25)

1. Record the voices first, trim silence, and set each shot length from the real audio (rounded up to a whole number of seconds).
2. Draw a 16:9 first frame with the characters and the scene in the same image (no green screen). Body sizes follow real-world proportions. Eye lines are drawn in the first frame and written second-by-second for video.
3. Writing prompts and reviewing prompts are separate. A 14-item checklist must pass before anything is generated.
4. An image model makes the first frame; it is checked at close range before any video is requested.
5. A video model makes a 720p, 5-second image-to-video shot.
6. A 4 fps frame strip is pulled and checked by hand.
7. The model’s own audio is discarded. Code composites the recorded voices and subtitles.

Default delivery for new work: 1280×720, 24 fps, H.264 + AAC, dialogue loudness at −16 LUFS.

Retired early methods (no longer used for new work): a green-screen clip library, a Blender/3D character path, and stop-motion assembled from stills as the main path. Those routes produced earlier tests, including the asset reel below.

## Asset reel (not an episode)

[media/character-animation-reel.mp4](../media/character-animation-reel.mp4) (about 60 s, 540×960, 1.6 MB): 18 short clips of the cockatoo character (wing flap, crest raising, head tilt and blink, walk, preening). These are reusable action assets from 2026-11-10, not story episodes. Rejected takes are kept out of the reel.

![Reel contact sheet](../images/animation-reel-contact-sheet.png)

Earlier “When?” process samples (a 10-second 16:9 pipeline test on 2026-11-25, and older vertical tests from late October) also exist in the private project files; they are tests, not finished episodes.
