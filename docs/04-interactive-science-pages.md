# 4. Interactive science pages

A set of single-file, offline web pages that teach one science idea each through a live 3D scene plus short "levels". Each page is self-contained HTML with a bundled 3D engine (Three.js r160) and runs from a double-click, no network. They are the playable part of an interactive science-learning web app (design below). The source repos are private; this page shows screenshots and verified numbers.

Pages finished so far: **pendulum, contour maps, why we have seasons, simple circuits**, plus 3D solids and orthographic views (several versions of each; about 30 prototype folders in the lab repo).

What they share:

- One design system: idea and "why it works" on the left, 3D scene on the right, a readings-and-controls strip that belongs to the scene.
- Eight levels (six for seasons) per page, walking from first idea to everyday use to a free lab.
- Live readouts computed from the equations, marked as *calculated* (for example the pendulum integrates the real equation with RK4 at 1/240 s steps, with no small-angle shortcut; the circuit page re-solves the circuit from the parts actually connected).
- Chinese, English, and bilingual display; System, Day, and Night themes; a recording mode for screen capture.
- Linked inset views (angle chart, top-down map, schematic) that read the same state as the 3D scene.
- Offline: textures and terrain are embedded (real elevation data for the contour page, public-domain Earth imagery for seasons).

Author-reported automated test counts per page: pendulum 876/876, contour maps 138/138, seasons 320/320, simple circuits 1,491/1,491 (end-to-end, live-interaction, visual, and theme tests).

| Pendulum | Simple circuits |
|---|---|
| ![pendulum](../images/science-en-pendulum.png) | ![circuits](../images/science-en-circuits.png) |

| Contour maps (real terrain, live shoreline) | 3D solids (Chinese UI) |
|---|---|
| ![contour](../images/science-en-contour.png) | ![solids](../images/science-solids.png) |

## The app design behind the pages

- **A player, not a textbook.** The app mounts knowledge bases that follow one open spec (knowledge base spec 0.1: manifest, subjects, points, widgets, media; every point has at least three auto-gradable questions and works offline).
- **Two modules:** a strict study mode (lesson, judgment, review, daily plan) and a free-play space (question inbox, free chat with an AI, a creation bench).
- **Offline-first PWA** across desktop, tablet, and phone with encrypted device sync through a self-hosted relay.
- **Prerequisites must be learned first;** progress is mastery-based, with spaced review.
- A sample knowledge base (binary numbers: 20 points, 4 interactive widgets) and a command-line validator exist.

Status: requirements, spec, sample knowledge base, and the first development brief are written; the pages above are the playable part.
