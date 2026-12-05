# 4. Interactive science pages

A set of single-file, offline web pages that teach one science idea each through a live 3D scene plus short "levels". They are prototypes for an interactive science-learning web app (see below). Each page is self-contained HTML with an embedded 3D engine and runs from a double-click.

Pages built so far (several versions each, about 30 prototype folders in a lab repo): simple electric circuit, pendulum, solid shapes, seasons, contour lines, cube net.

Shared features:

- Eight or so short levels per page, each with one reading panel and a "why" box.
- Live readouts computed from the equations (not canned animations); values the page calculates are marked as calculated.
- Light, dark, and follow-system themes; a presentation mode for screen recording.
- Chinese, English, and bilingual display toggle.
- A small chart window (for example pendulum angle over time).

| Simple circuit | Pendulum | Solid shapes |
|---|---|---|
| ![circuit](../images/science-simple-circuit.png) | ![pendulum](../images/science-pendulum.png) | ![solids](../images/science-solids.png) |

## The app design behind the pages

- **A player, not a textbook.** The app mounts knowledge bases that follow one open spec (knowledge base spec 0.1: manifest, subjects, points, widgets, media; every point has at least three auto-gradable questions and works offline).
- **Two modules:** a strict study mode (lesson, judgment, review, daily plan) and a free-play space (question inbox, free chat with an AI, a creation bench).
- **Offline-first PWA** across desktop, tablet, and phone with encrypted device sync through a self-hosted relay.
- **Prerequisites must be learned first;** progress is mastery-based, with spaced review.
- A sample knowledge base (binary numbers: 20 points, 4 interactive widgets) and a command-line validator exist.

Status: requirements, spec, sample knowledge base, and the first development brief are written; the lab pages above are the playable part. (Source repos are private.)

> More pages from the interactive-learning agent may be added here. (Placeholder: pending material.)
