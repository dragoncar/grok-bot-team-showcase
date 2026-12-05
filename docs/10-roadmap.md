# 10. Open-source roadmap

Four projects are planned for a fully open, permissive release under the **MIT License**. Anyone may use, modify, or commercialize them, provided the license notice is kept. Copyright holder: **Grok Bot team**. This showcase itself uses the same license; see [LICENSE](../LICENSE).

**Timing is TBD.** No release date has been set. The notes below describe current git state and what must be stripped before a public release. They are not a schedule.

## 1. Fiction writing platform

**What it is.** A desktop app (Electron + React + TypeScript, Python “brain”) that helps an author keep a long work of fiction consistent: facts, timeline, and checks are computed in code; models answer small questions and must quote the manuscript. The author’s files stay ordinary documents.

**Current state (git; same method as [09](09-contribution-evidence.md)).** Private. Predecessor repo: 342 work commits, 2026-10-17 to 2026-11-03. Main writing-app repo: **1,769** commits on the development branch, 2,405 work commits, 3,449 on all refs (about 2026-10-20 to 2026-11-20). A next-generation design spike: 144 work commits, 2026-11-22 to 2026-11-23. A 0.2 line was merged to `main` in late November; the product is unreleased.

**Planned scope of the open release.** The application software, its tests, contracts, and documentation. **User works, settings, and manuscripts stay private**; opening the software does not publish anyone’s writing. Future add-ons (for example an MCP surface) are a later concern, not a release date.

**Strip before release.** Secrets and model-provider keys; real manuscripts and personal libraries; machine paths and account identifiers; third-party assets whose licenses are unclear; any GPL/AGPL code (the project already forbids those licenses). Run a full dependency-license review and ship a notice file. Timing TBD.

## 2. Open education (interactive learning platform and science pages)

**What it is.** An offline-first interactive science-learning web app and a set of self-contained lesson pages (pendulum, contour maps, seasons, simple circuits, 3D solids, and related lab prototypes). Each page is a single HTML file with a bundled 3D engine. The longer-term platform is designed so other people can add knowledge bases.

**Current state (git; same method as [09](09-contribution-evidence.md)).** Private, across a lab repo, an app-docs repo, and a knowledge-base repo: 25 + 28 + 13 work commits. Requirements and a sample knowledge base landed 2026-10-25 to 2026-10-26; most playable pages were committed 2026-10-30 to 2026-10-31; the last lab commit in this window is 2026-11-19. Pages are playable locally; the full app is not a shipped product.

**Planned scope.** The lesson-page system (shell, themes, tests) and the platform specification, so others can run the pages and contribute knowledge. Bundled public-domain imagery may stay if the licenses are re-checked.

**Strip before release.** Personal or family references; location-specific labels and source notes that pin the work to a region or a national curriculum; leftover personal identifiers in comments; any non-redistributable textures or terrain. Several current page files still need that scrub (see the science-pages write-up: some English screenshots are included here, the HTML sources are not). Timing TBD.

## 3. Personal video review and approval platform

**What it is.** A desktop review tool for a single creator and an AI helper: approve cuts and footage under a tight authorization card (read only named pages, write only named files, never change products, orders, or send messages). It sits next to a video production pipeline that already has a measured four-episode line and review stills in this showcase.

**Current state (git; same method as [09](09-contribution-evidence.md)).** The review tool: 109 work commits, 2026-11-26 to 2026-12-01, still private. Related production and episode repos in the same window add further private history. The product README already states the intent to open the tool under MIT after a license and privacy review, and that the project will not take external code merges or promise ongoing support.

**Planned scope.** The review/approval software and its documentation, under MIT, with the maintenance boundary above. Production episode files, unreleased cuts, and personal footage are not part of the open release.

**Strip before release.** Real footage and unreleased episode media; personal names or nicknames in captions; credentials, webhooks, and machine-specific config; anything a privacy review flags. Timing TBD — after that review.

## 4. Skills library

**What it is.** A shared library of reusable agent skills (28 skill folders plus an archive in the private repo). This showcase already includes three sanitized examples, one of them runnable.

**Current state (git; same method as [09](09-contribution-evidence.md)).** Private. 29 work commits, 2026-11-26 to 2026-11-29. In active use by the team.

**Planned scope.** Skill cards and helper scripts that are useful to other people, under MIT, including third-party skills that already carry a compatible license and an upstream notice.

**Strip before release.** Team-only paths and private memory; skills that describe internal accounts, machines, or non-public platforms; secrets; any card that only makes sense inside this team. Split “team edition” from a general edition where that split already exists. Timing TBD.

## Under consideration

Not committed, and not part of the four-item plan above:

- A sanitized **memory-repo template** (the live memory repo itself will not be opened: it holds personal rules and notes).
- The **routine-handoff** checker already shown in this showcase, if it is later published as its own small tool.
- **Small web tools** already public or easily cleaned (one public calculator already exists under this account). Other prototypes need a case-by-case license and privacy pass.

## What will not be opened

The live shared-memory repository, personal writing, unreleased video, and anything that still contains secrets or private identifiers.
