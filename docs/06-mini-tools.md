# 6. Small web tools

Offline, single-file web widgets built as companions for short videos and as utilities. Each runs from a double-click with no network. Source repos are private.

| Tool | What it is |
|---|---|
| Literary price calculator | Pick a character from a classic novel and see how many catties of crab one month's allowance buys, based on one price quoted in the book. States its one assumption explicitly instead of hiding it. |
| Crying ranking | A ranked board of how often each character cries across the whole novel, with per-character cards; built from counted data. |
| Two-dog theater | A small animation toy with two dog characters. |
| Tool index page | A single-file index of small tools, with a 3D exploded view of a pair of sandals as the first entry (built in pure code, with a rebuild script from source and a checksum). |

| Ranking tool | Tool index |
|---|---|
| ![ranking](../images/minitool-ranking.png) | ![index](../images/minitool-index.png) |

Notes on how they were built: each tool has a build script, tickets that describe the change, and acceptance screenshots; the index tool has a documented procedure for adding a new tool (drop an HTML file, add one JSON entry, run the build).

## Unreleased feasibility sample

A browser-side prototype that turns one photo into a short “journey” video (canvas + `MediaRecorder`, 540×960, 7.6 s). It was a container test, not a shipped product, and is still unreleased. The sample photo is a third-party stock picture; the owner cleared this still for publication.

![Photo-journey keyframes](../images/minitool-photo-journey-keyframes.png)

