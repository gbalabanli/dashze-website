# Phase 01: Foundation — Repo, Astro Scaffold, Design Tokens, Deploy Skeleton

## Phase Metadata
- Status: Complete
- Last Updated: 2026-12-07
- Duration Target: 1 session
- Related Master Plan: [../master_plan.md](../master_plan.md)

## Objective
Turn the empty `DashzeWebsite/` folder into a clean Astro static project with a Dashze-specific design-token layer, shared base layout, asset folders, and a GitHub Pages deploy skeleton — so Phases 02–05 build on a stable base.

## Entry Criteria
- `DashzeWebsite/` exists and is empty.
- Node ≥ 20 and npm are available (verified Node v24.11.0 / npm 11.6.1 on 2026-12-07).
- `dashze.com` is on Cloudflare (confirmed; currently returns 525).
- Source repos are readable: `../AirminoWebsite` and `../PosturePlanApp`.
- The parent `agents` folder is a separate git repo; this project must get its own repo.

## In Scope
- `git init -b main` inside `DashzeWebsite/`; do not touch the parent repo.
- `package.json` (`astro` + `@astrojs/sitemap`), `astro.config.mjs` (`site: https://dashze.com`, `base: '/'`, `output: 'static'`), `tsconfig.json` (strict).
- `src/styles/tokens.css` — port the Airmino token structure and re-skin:
  - ink/paper/line/muted scales
  - violet accent, mint, category accents (business blue, games orange, fitness green)
  - radius, shadow, mono/sans stacks
- `src/layouts/Base.astro` — `<head>` skeleton, skip link, header, footer, slot. Header/footer copy is final English copy, not lorem.
- `src/lib/site.ts` — base-aware `u()` helper and site constants (`SITE`, `EMAIL`, `LEGAL_NAME`, `LOCATION`).
- `src/lib/apps.ts` — typed app inventory stub (Posture Plus and concept apps).
- `src/styles/base.css`, `components.css` — reset, typography, buttons, cards, section shells, legal prose.
- `public/` — `CNAME` (`dashze.com`), `robots.txt`, `favicon.svg`, placeholder icon, empty `apps/` folders.
- `.github/workflows/deploy.yml` — build + upload `dist/` + deploy to Pages.
- `.gitignore`, `README.md`, `AGENTS.md` stub.
- Local verify: `npm install`, `npm run build`, `npm run preview`.

## Out Of Scope
- Full home page sections (Phase 02).
- App detail content and screenshots (Phase 03).
- Legal copy (Phase 04).
- DNS changes (Phase 05).
- Any client-side JS, analytics, or CMS.

## Dependencies
- Upstream: none.
- External: GitHub repo name/visibility decision (default `<owner>/dashze-website`, public).
- Read-only reference: Airmino tokens/layout; no Airmino content is copied.

## Deliverables
- Independent git repo with initial commit on `main`.
- Astro project that builds `dist/index.html` and `dist/404.html`.
- Token file with the Dashze palette and type scale.
- Base layout rendering header/footer at 1440 px and 390 px.
- `public/CNAME` containing `dashze.com`.
- Valid Pages workflow.
- `.gitignore` excluding `node_modules/`, `dist/`, `.astro/`, `.logs/`.

## Acceptance Criteria
- `git rev-parse --show-toplevel` prints `.../DashzeWebsite`, not the parent `agents` repo.
- `npm install` completes with no vulnerabilities that block the build.
- `npm run build` exits 0 and emits `dist/index.html`, `dist/404.html`, `dist/sitemap-index.xml`.
- `npm run preview` serves `/` with HTTP 200 and the branded header/footer.
- No `Airmino`, `Verdict`, or `Ledgerline` strings anywhere in `src/` or `public/`.
- `CNAME` is exactly one line: `dashze.com`.
- Workflow uses `actions/configure-pages`, `actions/upload-pages-artifact`, `actions/deploy-pages`, with `pages: write` and `id-token: write`.
- No secrets, tokens, or absolute local paths committed.

## Progress Snapshot
### Delivered So Far
- Astro 7.4 project in `DashzeWebsite/` with `output: 'static'`, `site: https://dashze.com`, `base: '/'`, `trailingSlash: 'always'`, and `compressHTML: false` (preserves inline-text spacing).
- Design tokens (`tokens.css`), reset/utilities (`base.css`), components (`components.css`).
- `Base.astro` with skip link, sticky header, mobile `<details>` menu, footer, canonical/OG/Twitter metadata, and JSON-LD slot.
- Typed app inventory (`src/lib/apps.ts`) and site constants (`src/lib/site.ts`).
- `public/CNAME` (`dashze.com`), `robots.txt`, `site.webmanifest`, favicon SVG/PNG, apple-touch icon, OG image.
- `.github/workflows/deploy.yml` (Astro build → upload `dist/` → Pages).
- `tool/generate_assets.py` for the brand mark, favicon set, OG image, and screenshot optimization.
- Verified: `npm run build` → 8 routes, exit 0; `astro preview` serves `/` at 200.

### Known Gaps / Deferred Items
- GitHub repo creation, Pages enablement, and Cloudflare DNS cutover (Phase 05).
- `support@dashze.com` mailbox verification (Phase 05).

## Risks And Blockers
- **Risk:** `npm create astro` is interactive and blocks automation. **Mitigation:** hand-write the minimal scaffold instead of running the wizard.
- **Risk:** nested repo confusion. **Mitigation:** run every git command from `DashzeWebsite/` and verify `--show-toplevel`.
- **Risk:** token drift from Airmino. **Mitigation:** copy structure, not values; document the Dashze palette in `docs/design/brand-system.md` before coding.
- **Risk:** Astro version mismatch. **Mitigation:** pin a known build (`astro ^7.3.8`, matching the working Airmino project) and verify the build immediately.

## Exit Criteria
- Base layout + tokens + build commands are stable enough for Phase 02 to add sections without touching the shell.
- `README.md` documents `npm install`, `npm run dev`, `npm run build`, `npm run preview`.
