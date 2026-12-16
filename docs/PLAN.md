# Repository Plan

## Core Goal

Turn this repository into a **simple, Git-backed writers' room user space** for creating the *Breaking Bad* Alternate Universe parody from rough brainstorming all the way to locked final scripts:

1. **Backbone first:** Start from an easy-to-browse 62-episode template of *Breaking Bad* (`S01E01`–`S05E16`) so every writer knows what happens in each episode, who knows what, and which recast characters appear.
2. **Riff wide before locking:** Let multiple contributors freely drop raw riffs, alternate castings, running gags, and wild lore ideas into conflict-free Markdown files without learning complicated Git workflows or building custom server software.
3. **Fill in all the gaps:** Gradually connect episode-to-episode setups and payoffs, resolve open gap checklists, graduate major forks through a plain-Markdown `decisions/` log, and keep funny runner-up ideas alive as `alternate` cuts.
4. **Draft & lock:** Write Fountain-format scenes (`parody/scripts/`) alongside the original beats and review continuity across the entire run.

See [**docs/COLLABORATION-PLAN.md**](COLLABORATION-PLAN.md) for the complete multi-user Git-as-backend workflow and rollout plan.

---

## Track A · Creative Writers' Room (Primary Workflow)

### 1. 62-Episode *Breaking Bad* Template (`episodes/`)
- Every episode (`S01E01`–`S05E16`) lives in its own Markdown sheet under `episodes/s01/`–`episodes/s05/`, pre-populated with:
  - Original screen order, character knowledge state, and continuity guardrails (from `original/continuity.json`).
  - Clickable earlier-setup and follow-through links across all 5 seasons.
  - Credited recast characters appearing in that episode alongside their current AU actor options.
  - Act-by-act rough planning slots (`Teaser`, `Act I`–`Act IV`), active running gags, explicit `- [ ]` gap checklists, and an append-only Writers' Scratchpad.
- Each episode tracks its own stage: `template` → `riffing` → `outlined` → `drafting` → `locked`.

### 2. Riffing & Writing Sessions (`sessions/`)
- Every brainstorm, chat dump, or co-writing session gets a brand-new dated file (`sessions/YYYY-MM-DD-topic.md`) so multiple writers never run into merge conflicts.
- Keepers graduate from `sessions/` into `episodes/`, `lore/`, or `decisions/`.

### 3. Shared AU Lore, Casting Board & Running Gags (`lore/`)
- [`lore/bible.md`](../lore/bible.md) — Core premise and tone rules (play the absurd straight; don't delete funny rejected ideas; keep the plot engine turning).
- [`lore/casting-board.md`](../lore/casting-board.md) — All 37+ recasted characters with attribution preserved for every contributor (Ged, Bradymac, AI, and future writers) plus an open wildcard section.
- [`lore/running-gags.md`](../lore/running-gags.md) — Recurring bits and props tracked from setup → escalation → payoff across episodes.
- [`lore/world-rules.md`](../lore/world-rules.md) — Alternate Albuquerque faction rules, universe boundaries, and *Better Call Saul* / *El Camino* Phase 2 hooks.

### 4. Parody & Canon Decisions (`decisions/`)
- One plain-Markdown file per major creative fork (`001-walt-jr-dual-casting.md`, `002-garage-finale.md`, etc.) with transparent lifecycle statuses: `riffing` → `proposed` → `locked` (or `alternate`).
- Every decision records options on the table, why it's funny, downstream episode impact, and room sign-off.

### 5. Scripts & Side-by-Side Scene Reviews (`parody/`)
- Plain-text `.fountain` scripts under `parody/scripts/` with inline `[[casting notes]]` for swaps and variants.
- Side-by-side comparison records under `parody/reviews/` rendered alongside original scenes in `build/review.html`.

### 6. Static Writers' Room Hub & Auto-Publishing (`tools/` + `.github/`)
- `python tools/review.py` validates all writers' room files and builds a self-contained static Writers' Room Hub (`build/index.html`) alongside `build/review.html` and `build/continuity.html` using only Python's standard library.
- GitHub Actions automatically validates PRs and deploys the live Writers' Room Hub to GitHub Pages on every push to `main`.
- GitHub Issue Forms (`.github/ISSUE_TEMPLATE/`) and pre-filled GitHub editor links in the Hub let anyone pitch gags, recasts, sessions, or decisions with zero Git CLI knowledge.

---

## Track B · Offline Reference & Research Support (Optional / As Needed)

These archival tools remain available in the repository whenever writers want deeper canon fact-checking, without ever blocking creative writing:

1. **Offline Wiki Snapshot (`tools/import_wiki.py`, `tools/wiki_index.py`, `tools/ingest_catalog.py`):** Import an English Breaking Bad Wiki XML archive into ignored `wiki/local/` to build searchable cast credits (`build/wiki-index.html`) and a full entity/beat continuity graph (`build/catalog.html`).
2. **Expanded Franchise Works (`original/lineage.json`):** Track *Better Call Saul*, *El Camino*, minisodes, and tie-ins when the room is ready to expand beyond the 62 core *Breaking Bad* episodes.
3. **Cast Photo & Licensing Reference (`media/wiki-photos.json`):** Record verified file URLs, attribution, and reuse status separately before embedding or publishing any wiki imagery.

---

## Architecture Decision

**Status:** Implemented and active.

- **Git is the backend:** All human-edited creative work lives in clean, small, conflict-resistant **Markdown** and **Fountain** files (`episodes/`, `sessions/`, `lore/`, `decisions/`, `parody/scripts/`). Structured canon metadata stays in `original/`.
- **Zero custom servers or databases:** Generated HTML views (`build/`) stay out of version control and rebuild automatically via a single zero-dependency Python command locally or in GitHub Actions → GitHub Pages.
- **Scale only when earned:** Stick to GitHub Web + Issue Forms + Static Hub now; add optional zero-server editors (Obsidian, `github.dev`, or `.pages.yml` for Pages CMS) only if non-technical writers want an extra visual layer.
