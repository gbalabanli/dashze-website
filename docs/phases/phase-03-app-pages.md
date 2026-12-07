# Phase 03: App Catalogue + Posture Plus + Concept Apps

## Phase Metadata
- Status: Complete
- Last Updated: 2026-12-07
- Duration Target: 1–2 sessions
- Related Master Plan: [../master_plan.md](../master_plan.md)

## Objective
Give Dashze Labs a credible app catalogue and a full destination for its first app. Posture Plus gets a page built from the real Play pack; the business, games, and fitness concepts are presented honestly, with no fake store links.

## Entry Criteria
- Phase 02 complete: shared components, `AppCard`, tokens, home page.
- Real assets copied into `public/apps/posture-plus/`:
  - `icon.png` (512×512)
  - `feature.png` (1024×500)
  - `screens/01-today.jpg` … `06-preview.jpg` (540×960)
- App facts verified in `docs/content-sources.md`.

## In Scope
- `/apps/` — catalogue page:
  - Page hero (“Every Dashze app, in one place.”).
  - Category filter bar using anchor links (`#business`, `#games`, `#fitness`), no JS.
  - Grouped sections: Business (2 concepts), Games (1 concept + workshop note), Fitness (Posture Plus + 1 concept).
  - Each card: icon/monogram, name, category, status, one-liner, chips, CTA or “In exploration”.
- `/apps/posture-plus/` — full app detail page:
  - Breadcrumb, icon, name, tagline, status pill (“Coming soon to Google Play”), primary disabled Play CTA, secondary “Read privacy policy”.
  - Real screenshot gallery: one hero screenshot + six thumbnails using CSS scroll-snap; no JS.
  - “What’s inside” — 8 programs, 9 routines, 33 exercises, 5/10/15/18/20/25-minute sessions, EN/TR UI, local progress, tick-gated player, video fallback.
  - “How it works” — three steps.
  - “Your progress stays on your phone” — local-only storage, no account, no ads, no analytics; YouTube disclosure link.
  - “Who it’s for” — desk workers, movement breaks, posture habit.
  - Medical disclaimer block, verbatim intent from the Play listing.
  - Support card (`mailto:support@dashze.com?subject=Posture Plus support`).
- Concept treatment:
  - Ledgerly and Deskflow (Business).
  - MoveDaily (Fitness).
  - Pocket Arcade (Games).
  - Every concept carries a **Concept** badge, no store link, and an “In exploration” footer.
- Cross-links: home featured app → Posture Plus page; home catalogue → `/apps/`; footer → `/apps/`.
- JSON-LD `SoftwareApplication` on the Posture Plus page.

## Out Of Scope
- Fake screenshots or mockups for concept apps.
- Live Play Store API calls or rating counts.
- iOS/App Store pages.
- User reviews or testimonials (none are verified).
- Dedicated pages for concepts (none are real).

## Dependencies
- Phase 02 components and `apps.ts`.
- Read-only assets from `../PosturePlanApp/store/play/`.
- Verified Play listing facts:
  - Posture Plus is not yet released: disabled CTA.

## Deliverables
- `/apps/` and `/apps/posture-plus/` routes.
- `public/apps/posture-plus/**` asset set with correct dimensions.
- App page components: `AppHero`, `ScreenshotGallery`, `AppCard`.
- `docs/content-sources.md` updated with every asset path and claim.

## Acceptance Criteria
- `/apps/` renders Posture Plus exactly once and all four concepts with a **Concept** badge.
- Posture Plus page shows 6 real screenshots at their native aspect ratio; no stretched or cropped UI text.
- The Posture Plus Play CTA is visibly disabled with `aria-disabled="true"` and no `href`.
- Every app page has exactly one `h1` and a logical `h2`/`h3` hierarchy.
- All image tags include `width`, `height`, `alt`, and `loading` (eager for hero, lazy for gallery).
- Gallery is keyboard-scrollable and usable without JS.
- No dead links; all internal links return 200.
- Lighthouse performance ≥ 90 on the app page.

## Progress Snapshot
### Delivered So Far
- `/apps/` catalogue with a category filter bar, 2-column app rows, a games workshop note, and a concept disclaimer.
- `/apps/posture-plus/` with real Play icon, six real screenshots, eight feature cards, three steps, privacy panel, audience cards, medical disclaimer, and support card.
- Shared `AppHero` and `ScreenshotGallery` components; app data centralized in `src/lib/apps.ts`.
- App status labels shortened on cards (“Coming soon”, “Concept”) to prevent badge overflow; the full status remains on the detail hero.
- All screenshots optimized to 540×960 JPEG; no broken images after eager load.
- Lighthouse `/apps/posture-plus/`: **99 / 100 / 100 / 100**.

### Known Gaps / Deferred Items
- Posture Plus Play URL and release date (CTA intentionally disabled).
- Real business/games/fitness app names and assets.
- iOS link (not released).

## Risks And Blockers
- **Risk:** copying 1080×1920 screenshots directly makes pages heavy. **Mitigation:** serve 540×960 variants, lazy-load the gallery, keep the hero at ~480 px.
- **Risk:** Posture Plus screenshots contain Turkish/English differences. **Mitigation:** use the English set on the English site; note the Turkish set for Phase 06.
- **Risk:** concept cards read as announcements. **Mitigation:** section intro says “ideas we are testing”, badge on every card, no dates or store buttons.

## Exit Criteria
- Posture Plus has a complete page; Phase 04 can link the standalone policy from it.
- Shared app-page components are stable enough for future apps.
