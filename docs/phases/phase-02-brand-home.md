# Phase 02: Brand System + Landing Page

## Phase Metadata
- Status: Complete
- Last Updated: 2026-12-07
- Duration Target: 1–2 sessions
- Related Master Plan: [../master_plan.md](../master_plan.md)

## Objective
Define the Dashze visual identity and ship the complete landing page: a calm, credible studio home that explains the three app categories, features the real apps, and earns trust through privacy and craft.

## Entry Criteria
- Phase 01 complete: tokens, base layout, build/preview green.
- Brand system documented in `docs/design/brand-system.md` and wireframes in `docs/design/wireframes.md`.
- Real Posture Plus icon and screenshots available.

## In Scope
- Brand assets:
  - `public/logo/dashze-mark.svg` — rounded-square mark with three stacked dashes.
  - `public/logo/dashze-wordmark.svg` — lowercase wordmark.
  - Inline logo lockup in the header/footer.
  - `favicon.svg`, `favicon.png` (32), `apple-touch-icon.png` (180).
- Home page (`src/pages/index.astro`) with these sections:
  1. **Hero** — eyebrow (“A solution lab · Istanbul”), H1 (“Small apps. Serious craft.”), lede, two CTAs, micro trust line, device collage.
  2. **Trust strip** — local-first · no ad SDKs · no account walls · built in İstanbul.
  3. **Featured app** — Posture Plus hero card with icon, screenshot, feature chips, status, CTAs.
  4. **App catalogue** — real apps + labelled concepts, filterable by category via anchors (no JS).
  5. **Category grid** — Business, Games, Fitness with distinct accents and one-line positioning.
  6. **Principles** — four build principles (Local-first, One job done well, Calm by default, Honest privacy).
  7. **Studio** — short about block with Istanbul/independent/craft copy.
  8. **Privacy teaser** — “Read the policy in plain English” + link.
  9. **FAQ** — 5–6 questions.
  10. **Contact CTA** — email + response expectation.
  11. **Footer** — apps, company, legal, contact, copyright.
- Device collage using real Posture Plus screenshots, built with CSS transforms; no composited fake UI.
- Responsive breakpoints: 1100, 900, 680, 420 px.
- Zero client JS; mobile nav uses `<details>`/`<summary>` or a CSS-only pattern.
- Subtle hover/focus transitions; `prefers-reduced-motion` disables transforms.

## Out Of Scope
- App detail pages (Phase 03).
- Legal page bodies (Phase 04).
- SEO metadata beyond the home page baseline (Phase 05).
- Client-side filtering, animation libraries, video backgrounds.

## Dependencies
- Phase 01 tokens + Base layout.
- Real screenshots: `../PosturePlanApp/store/play/screenshots/en/phone-01-today.png`, `phone-02-player-playing.png`.
- Real Posture Plus screenshots: `../PosturePlanApp/store/play/screenshots/en/`.
- Copy facts from `docs/content-sources.md`.

## Deliverables
- Brand mark + wordmark + favicon set.
- Complete home page with all 11 sections.
- `src/components/` split: `Hero`, `TrustStrip`, `FeaturedApp`, `AppCard`, `CategoryGrid`, `Principles`, `Studio`, `PrivacyTeaser`, `Faq`, `FinalCta`, `Footer`.
- `src/lib/apps.ts` populated with real + concept apps.
- Responsive screenshots/notes in the phase progress snapshot.

## Acceptance Criteria
- Home renders at 1440, 1024, 390, and 360 px with no horizontal scroll or overlapping text.
- Header is sticky, blurs the page behind it, and keeps the CTA visible at 360 px.
- Hero H1 is readable at 360 px without clipping; line length ≤ 18 words.
- All 11 sections are present in source order and visually distinct.
- Every app card shows: icon, name, category, status, one-line description, and a valid link or disabled CTA.
- Concept apps visibly carry a **Concept** badge and no store link.
- No external font/script/image requests; `document.fonts` uses system fonts only.
- Keyboard tab order is logical; focus ring visible on all interactive elements.
- Lighthouse accessibility ≥ 95 on the local preview.
- No console errors or failed requests.

## Progress Snapshot
### Delivered So Far
- Brand system documented (`docs/design/brand-system.md`) and implemented as tokens: paper/ink surfaces, violet primary, category accents (blue/orange/mint).
- Generated mark (rounded violet tile + three white dashes), favicon SVG/PNG, apple-touch icon, 1200×630 OG image.
- Home page sections shipped in order: hero with device collage, trust strip, featured Posture Plus card, three category cards, six-card catalogue (five apps + workshop card), four principles, studio note, privacy teaser, six-question FAQ, dark contact CTA, five-column footer.
- Hero eyebrow is “A solution lab · Istanbul”. The three hero phone contents are illustrated business/games/wellbeing mockups from `tool/hero_illustrated.html` (not real app captures); the featured Posture Plus card still uses a real screenshot.
- Hero polish: removed the notch slit, fixed concentric frame/image radii and added a paper screen placeholder, reduced fan overlap, removed tiny nav labels, enlarged the lede/CTA text, and switched the screens to WebP 1x/2x with a JPEG fallback plus `decoding="sync"`.
- Mobile nav uses native `<details>`; no client JS.
- Responsive verified at 1440, 1024, 433, 390, and 360 px; 0 horizontal overflow.
- Lighthouse home: **100 / 100 / 100 / 100**.

### Known Gaps / Deferred Items
- Real business/fitness app names and screenshots (concepts only).
- Final owner review of the hero line, studio paragraph, and concept names.
- Turkish translation of the home page (Phase 06).

## Risks And Blockers
- **Risk:** device collage becomes heavy or blurry. **Mitigation:** use one 1080×1920 screenshot per device at `loading="lazy"`/explicit dimensions; CSS `object-fit: cover`; no upscaling beyond 1×.
- **Risk:** too many sections make the page feel long. **Mitigation:** alternate white/paper bands, keep section intros to one sentence, cap catalogue at 6 cards.
- **Risk:** violet + three category colors looks noisy. **Mitigation:** category colors appear only on small badges/borders; the page stays ink-on-paper with violet CTAs.
- **Risk:** placeholder concepts read as announcements. **Mitigation:** section intro explicitly says “Concepts we are exploring”, badge on every card, no dates.

## Exit Criteria
- Home page is content-complete and responsive; Phase 03 can link to `/apps/` and app detail routes.
- Brand assets are reusable across app pages and legal pages.
