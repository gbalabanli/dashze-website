# Dashze Website Master Plan

## Planning Metadata
- Last Updated: 2026-12-08
- Owner: Dashze Labs
- Canonical domain: https://dashze.com
- Planning Horizon: empty folder → Astro static brand site → app pages → Google Play–ready privacy pages → Cloudflare/GitHub Pages launch → optional Turkish localization
- Overall Status: Built and verified locally. GitHub repo + Pages deploy live; Phases 01–04 complete; Phase 05 in progress (Cloudflare DNS cutover pending); Phase 06 deferred.

## Project Goal
Ship **dashze.com** as the public home of **Dashze Labs**, an independent mobile app studio building focused apps for **business, games, and fitness**. The site must do three jobs at once:

1. **Brand landing** — explain who Dashze Labs is, what it builds, and why its apps are different (local-first, calm, ad-free where possible).
2. **App catalogue** — feature the real shipping app (**Posture Plus**) plus clearly-labelled upcoming concepts, with a dedicated app page and store status.
3. **Google Play compliance** — host a master privacy policy plus a standalone Posture Plus policy that can be pasted into Play Console, backed by a data-safety answer matrix.

The visual language is adapted from the existing Airmino website theme (clean light surfaces, ink/paper tokens, mono micro-labels, generous whitespace) and re-skinned with a Dashze identity: violet primary, category accents (business blue, games orange, fitness green), and a custom “stacked dashes” mark.

## Current Status Snapshot
- Complete: discovery of the reference theme (`../AirminoWebsite`) and the first app (`../PosturePlanApp`, Posture Plus).
- Complete: product decisions — Astro static + GitHub Pages, Cloudflare DNS for `dashze.com`, light theme with a new accent, one master policy + per-app page, **Dashze Labs** as the public studio/developer name.
- Complete: Astro project + brand assets + 8 routes; build green; mobile QA at 360/390 with zero overflow; internal links 200; no broken images after load; zero console errors.
- Complete: Lighthouse desktop — `/` 100/100/100/100, `/privacy/posture-plus/` 100/100/100/100, `/apps/posture-plus/` 99/100/100/100 (performance/a11y/best-practices/SEO).
- Complete: GitHub repo `<owner>/dashze-website` (public) created; Pages enabled with workflow builds; `cname=dashze.com` set; first Actions run `47810295285` green.
- Active: live at `https://dashze.com` through Cloudflare's Universal SSL (SSL mode Full, Always Use HTTPS on); `https://www.dashze.com/` 301s to the apex; all 8 routes return 200. Live Lighthouse is **100/100/100/100** after the illustrated hero and WebP/frame polish (99 after the first illustrated pass). Remaining: confirm the `support@dashze.com` mailbox and optional switch to GitHub's own certificate later.
- Not started: Turkish localization (Phase 06).

## Product Inventory
| App | Category | Package | Status at planning | Website treatment |
| --- | --- | --- | --- | --- |
| **Posture Plus** | Fitness | `com.dashze.postureplan` | Code complete; signing/AAB/Play submission outstanding | Featured app, full `/apps/posture-plus/` page, standalone policy |
| **Ledgerly** | Business | — | Concept only | Catalogue card labelled **Concept** |
| **Deskflow** | Business | — | Concept only | Catalogue card labelled **Concept** |
| **MoveDaily** | Fitness | — | Concept only | Catalogue card labelled **Concept** |
| **Pocket Arcade** | Games | — | Concept only | Catalogue card labelled **Concept**, plus a “games in the workshop” note |

> Concept names are product/design working names, not announcements. Every concept is marked in the UI and listed in `docs/content-sources.md`. Posture Plus is the only app in release.

## Success Criteria
- `dashze.com` resolves over HTTPS and serves the Astro build from GitHub Pages.
- `npm run build` emits static HTML for `/`, `/apps/`, `/apps/posture-plus/`, `/privacy/`, `/privacy/posture-plus/`, `/terms/`, `/support/`, `/404.html` (8 pages).
- The home page presents: hero, trust strip, featured Posture Plus, app catalogue, three category cards, build principles, studio note, privacy teaser, FAQ, contact CTA, footer.
- Posture Plus page uses the real Play icon and six real screenshots from `../PosturePlanApp/store/play/`.
- `/privacy/posture-plus/` is a standalone, complete policy that can be pasted into Play Console.
- The master policy explains the Posture Plus data path in plain English; the data-safety matrix maps every collected type to a Play Console answer.
- Lighthouse (desktop, production): Performance ≥ 95, Accessibility ≥ 95, Best Practices ≥ 95, SEO ≥ 95.
- Zero client-side tracking, zero cookies, zero third-party requests at runtime (fonts and images are self-hosted).
- Mobile layout is clean at 390 px and 360 px; no horizontal overflow; tap targets ≥ 44 px.
- Every navigation and footer link resolves; `sitemap-index.xml` and `robots.txt` are valid.
- `docs/launch/cloudflare-dns.md` is executed and verified with `curl`/`dig`.

## Scope Summary

### In Scope
- Separate git repository in `DashzeWebsite/` (not the parent `agents` repo).
- Astro static scaffold (`output: 'static'`), TypeScript strict, no UI framework.
- Design token port from the Airmino theme + Dashze re-skin (light theme, violet primary).
- Brand assets: inline SVG mark + wordmark, favicon SVG/PNG, apple-touch icon, OG image.
- Home page with the full section set listed above.
- App catalogue and a Posture Plus detail page with a real screenshot gallery.
- Master privacy policy + Posture Plus policy + terms + support page.
- Data-safety matrix for Play Console.
- SEO: per-page title/description/canonical/OG/Twitter, JSON-LD (`Organization`, `SoftwareApplication`), sitemap, robots, 404.
- Accessibility: landmarks, skip link, focus states, contrast AA, reduced motion.
- GitHub Actions workflow deploying `dist/` to GitHub Pages.
- `public/CNAME` = `dashze.com`; Cloudflare DNS runbook; `www` → apex redirect.
- Launch verification: build, preview, route checks, live checks.

### Out Of Scope
- Backend, CMS, auth, database, forms with server storage.
- Real store links for unreleased apps (disabled buttons + “Coming soon”).
- Payments, checkout, subscriptions.
- Blog / changelog / press kit (planned later; the structure leaves room).
- Analytics, cookies, consent banners, heatmaps.
- Full Turkish localization (deferred to Phase 06).
- App Store (iOS) pages.
- Creating or modifying the Posture Plus app itself.
- Google Play Console submission on the owner's behalf.

## Assumptions And Open Questions

### Assumptions
- **Dashze Labs** is the public studio/developer name used on this site, in the privacy policy, and in Google Play. “Dashze” remains the short brand and domain.
- Repository lives under `<owner>/dashze-website` (public, required for GitHub Pages on the Free plan).
- GitHub Pages hosts the build; Cloudflare remains the DNS provider for `dashze.com`.
- Cloudflare apex A/AAAA records point at GitHub Pages and stay **DNS only** (grey cloud) so Pages can issue TLS. `www` is proxied and 301s to the apex.
- `support@dashze.com` will be created/verified in the existing Outlook mailbox before Play submission. Cloudflare Email Routing is not enabled while Outlook MX is in use. Until then, `mailto:` links still open the user's mail client.
- The studio address is **Aydınevler Mahallesi 32/3, 34854 İstanbul (Anadolu), Türkiye**.
- Posture Plus launches under the Dashze Labs developer identity.
- The site is English-first. Turkish is a later phase because Posture Plus is Turkish-first in the store.
- Concept apps (business/games/fitness) are placeholders; no store links or download claims are shown.

### Open Questions
- Final GitHub repo name/visibility (`<owner>/dashze-website`, public) — confirm before any rename.
- Does the owner want a full Turkish site at launch? Current plan: English launch + Phase 06 Turkish.
- Should concept apps be shown at all, or reduced to “Business apps in development” without names? Current plan: show named concepts with a **Concept** badge.
- Cloudflare API token availability for automated DNS cutover; otherwise the runbook is executed manually in the dashboard.
- Final legal entity/trade-name registration for “Dashze Labs” and whether the full street address should stay public.

## Delivery Strategy
Five forward-only phases, each independently reviewable with `npm run build` + `astro preview`:

1. **Foundation** — repo, Astro scaffold, tokens, base layout, deploy skeleton, asset folders.
2. **Brand + Home** — brand system, mark/wordmark, home page sections, responsive polish.
3. **App Catalogue + Posture Plus** — catalogue grouped by category, Posture Plus page with real screenshots and store status.
4. **Legal + Privacy** — master policy, standalone Posture Plus policy, terms, support, data-safety matrix.
5. **SEO + QA + Launch** — metadata, sitemap, 404, accessibility, performance, GitHub Actions, Cloudflare DNS, live verification.

Phase 06 (Turkish localization) is planned but deferred until after the English site is live.

Phases 02 and 03 share the same layout/tokens from Phase 01. Phase 04 depends on the app inventory from Phase 03. Phase 05 gates launch and must not start until Phase 04 content is frozen.

## Phase Index
| Phase | Status | Goal | Depends On | Document |
| --- | --- | --- | --- | --- |
| Phase 01 | Complete | Repo + Astro scaffold + design tokens + deploy skeleton | None | [phase-01-foundation.md](phases/phase-01-foundation.md) |
| Phase 02 | Complete | Brand system + full landing page | Phase 01 | [phase-02-brand-home.md](phases/phase-02-brand-home.md) |
| Phase 03 | Complete | App catalogue + Posture Plus page | Phase 01, Phase 02 | [phase-03-app-pages.md](phases/phase-03-app-pages.md) |
| Phase 04 | Complete | Master privacy policy + Posture Plus policy + terms/support | Phase 03 | [phase-04-legal-privacy.md](phases/phase-04-legal-privacy.md) |
| Phase 05 | In Progress | SEO, accessibility, performance, deploy, Cloudflare cutover | Phase 04 | [phase-05-seo-launch.md](phases/phase-05-seo-launch.md) |
| Phase 06 | Deferred | Turkish localization + translated policies | Phase 05 | [phase-06-localization.md](phases/phase-06-localization.md) |

## Phase Gates
- **Gate A (after 01):** repo exists, `npm install` and `npm run build` pass, preview serves `/` with nav/footer, Actions workflow YAML is valid, `public/CNAME` exists.
- **Gate B (after 02):** home page contains all 11 sections; responsive at 1440/1024/390/360; zero console errors; no third-party runtime requests; Lighthouse a11y ≥ 95 locally.
- **Gate C (after 03):** `/apps/`, `/apps/posture-plus/` render with real assets; every status label is accurate; no broken image paths.
- **Gate D (after 04):** `/privacy/`, `/privacy/posture-plus/` are complete, internally consistent, and match the data-safety matrix; `/terms/` and `/support/` live.
- **Gate E (after 05):** `dashze.com` serves the production build over HTTPS; `www` 301s to apex; sitemap/robots valid; Lighthouse targets met; all routes return 200; no secrets committed.

## Quality Targets
- **Static-only:** no server runtime, no framework hydration, no client JS required for navigation or content.
- **Performance:** critical CSS + HTML under ~180 KB per route; images lazy-loaded below the fold; real screenshots served at display size.
- **Accessibility:** semantic landmarks, one `h1` per page, logical heading order, visible focus, AA contrast, `prefers-reduced-motion` respected.
- **Privacy:** no cookies, no analytics, no external fonts, no embedded trackers; the only outbound links are user-initiated (`mailto:`, Play Store if/when live).
- **Maintainability:** app data in one typed module; shared layout/components; tokens in one CSS file; no duplicated nav/footer.
- **Content honesty:** no invented ratings, download counts, funding, awards, or certifications. Concept apps are labelled.

## Cross-Phase Dependencies
- `src/styles/tokens.css` + `src/layouts/Base.astro` (Phase 01) are consumed by every later phase and freeze before Phase 05.
- `src/lib/apps.ts` app inventory (Phase 03) is the single source for catalogue cards, footer links, and policy app tables (Phase 04).
- Real asset copies from `../PosturePlanApp/store/play/` are read-only sources; copy into `public/apps/posture-plus/`, never edit originals.
- Privacy policy text (Phase 04) must match the app behaviours documented in the Posture Plus repo:
  - local-only storage, no account, no analytics, optional YouTube embed.
- Cloudflare DNS (Phase 05) depends on the repo/Pages URL from Phase 01 and the final CNAME from Phase 05.
- Phase 06 depends on frozen English copy and a native Turkish review.

## Major Milestones
- **M0** Repo + scaffold: `DashzeWebsite/` has its own git repo, Astro builds, preview serves a stub.
- **M1** Home live locally: branded landing with real app card and no placeholder lorem.
- **M2** App page: Posture Plus page with real screenshots.
- **M3** Play-ready: privacy URLs + data-safety matrix complete.
- **M4** Production: GitHub Actions green, `dashze.com` HTTPS live, `www` redirect verified.
- **M5** (optional) Turkish: `/tr/` routes and translated policies.

## End-State Deliverables
- Source repo with `src/`, `public/`, `docs/`, `.github/workflows/deploy.yml`.
- 8 production routes: `/`, `/apps/`, `/apps/posture-plus/`, `/privacy/`, `/privacy/posture-plus/`, `/terms/`, `/support/`, `/404.html`.
- Brand assets (mark, wordmark, favicon set, OG image, Posture Plus icon/screenshots).
- Privacy policy URLs ready for Google Play Console:
  - `https://dashze.com/privacy/posture-plus/`
  - `https://dashze.com/privacy/` (developer-level policy)
- `docs/content-sources.md` — provenance for every factual claim and placeholder.
- `docs/privacy/data-safety-matrix.md` — Play Console answers.
- `docs/launch/cloudflare-dns.md` — DNS + TLS + redirect runbook.
- Launch verification log with route status, console status, and Lighthouse scores.

## Global Risks And Decisions
- **Risk:** copying app metrics/screenshots from stale source folders. **Mitigation:** use only the checked-in Play pack listed in `docs/content-sources.md`; re-verify Posture Plus store status before launch.
- **Risk:** privacy policy drift between the site and the app. **Mitigation:** the standalone policy cites the same review date and facts as `PosturePlanApp/store/play/listing/listing.md` and `.ai/ARCHITECTURE.md`.
- **Risk:** Cloudflare “Full” SSL (not strict) encrypts to GitHub Pages but does not validate the origin certificate. **Mitigation:** the origin is GitHub Pages and the zone is under our control; if GitHub issues a `dashze.com` certificate later, switch the apex to DNS-only and use Full (strict). Documented in the runbook.
- **Risk:** placeholder concept apps look like real announcements. **Mitigation:** visible **Concept** badge + no store buttons + a line in the section intro.
- **Risk:** Posture Plus's YouTube embed is misrepresented as “no data leaves the device”. **Mitigation:** disclose the embedded player in the policy and data-safety matrix; never claim absolute zero collection.
- **Decision (2026-12-07):** Astro static + GitHub Pages, Cloudflare DNS (user confirmed).
- **Decision (2026-12-07):** light Airmino-derived theme with a violet Dashze accent (user confirmed).
- **Decision (2026-12-07):** one master policy + a standalone Posture Plus policy (user confirmed).
- **Decision (2026-12-07):** placeholder apps across three categories, clearly labelled (user confirmed).
- **Decision (2026-12-07):** English launch, Turkish deferred.
- **Decision (2026-12-07):** use **Dashze Labs** as the public studio/developer name (better fit for Google Play than “Dashze Studio” or a personal name).
- **Decision (2026-12-07):** keep the Dashze site focused on Dashze Labs apps only; separate projects stay separate.

## Change Log
- 2026-12-07: Initial plan created. Scope locked: Astro static brand site, real Posture Plus page, master + standalone privacy policies, GitHub Pages on `dashze.com` via Cloudflare.
- 2026-12-07: Product inventory verified from source repos; `dashze.com` confirmed to return a Cloudflare 525 (zone exists, origin not configured).
- 2026-12-07: Phases 01–04 delivered locally. Astro 7.4 build green with 8 routes; real Posture Plus assets; master + app policy; terms/support; data-safety matrix; Cloudflare runbook. Mobile overflow 0 at 360/390; all internal links 200; no broken images; zero console errors. Lighthouse: home 100/100/100/100, privacy 100/100/100/100, app page 99/100/100/100.
- 2026-12-07: Repository published at https://github.com/<owner>/dashze-website (public). GitHub Pages enabled (`build_type=workflow`), custom domain `dashze.com`. `https://dashze.com/` still returns 525 until the Cloudflare apex records are added.
- 2026-12-07: Removed the separate project from the site and docs; adopted **Dashze Labs** as the developer/studio name; regenerated the OG image and removed the unused assets. Route count reduced to 8.
- 2026-12-07: Cloudflare cutover completed. Removed parked apex A records and leftover Afternic NS records, added GitHub Pages A/AAAA records, and proxied them behind Cloudflare Universal SSL (SSL mode Full, Always Use HTTPS on). `https://dashze.com/` returns 200, `https://www.dashze.com/` returns 301 to the apex, and all 8 routes return 200. GitHub's own certificate was not issued in the launch window; Cloudflare terminates TLS.
- 2026-12-07: Disabled Cloudflare Email Address Obfuscation, Browser Integrity Check, and Bot Fight Mode because they injected `email-decode.min.js` and a challenge script into the live HTML. Purged the cache; the live page now has only the two JSON-LD scripts. Live Lighthouse: 100/100/100/100.
- 2026-12-07: Public support address changed to **support@dashze.com** across the site, policies, metadata, and docs; the privacy policy now says “email provider” rather than Cloudflare Email Routing because the zone uses Outlook MX. Repository history rewritten to a single commit authored by **Dashze Labs**; local build caches removed and the Cloudflare cache purged.
- 2026-12-08: Hero phone contents replaced with illustrated business/games/wellbeing mock screens generated from `tool/hero_illustrated.html`; hero eyebrow changed to “A solution lab · Istanbul”; studio heading uses “Dashze Labs — a solution lab in Istanbul”. Live Lighthouse after the new art: 99/100/100/100.
- 2026-12-08: Hero polish — removed the notch slit, fixed concentric frame/image radii and added a paper screen placeholder, reduced the fan overlap, removed tiny nav labels, enlarged the lede/CTA text, and switched the screens to WebP 1x/2x with a JPEG fallback plus sync decoding. Live Lighthouse after polish: 100/100/100/100.
