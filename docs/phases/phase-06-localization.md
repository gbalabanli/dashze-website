# Phase 06: Turkish Localization (Deferred)

## Phase Metadata
- Status: Deferred
- Last Updated: 2026-12-07
- Duration Target: 1–2 sessions after English launch
- Related Master Plan: [../master_plan.md](../master_plan.md)

## Objective
Add a Turkish version of the site so Posture Plus's Turkish-first audience can read the landing page and privacy policy in their language, without forking the codebase or breaking the English routes.

## Entry Criteria
- Phase 05 complete and stable for at least one release cycle.
- English copy frozen.
- A native Turkish reviewer is available (owner or contractor).
- Decision made on URL strategy: `/tr/` prefix (recommended) vs `tr.dashze.com`.

## In Scope
- Astro i18n routing with `en` default at root and `tr` under `/tr/`.
- Localized chrome: nav, footer, buttons, meta descriptions, 404.
- Localized home, apps index, Posture Plus page, privacy master, Posture Plus policy, terms, support.
- Language switcher preserving path/query/hash.
- `hreflang` alternates + `x-default`.
- Localized sitemap entries.
- Turkish legal review of the policy wording (not a literal machine translation).
- Keep English as the canonical fallback for missing strings.

## Out Of Scope
- Additional languages beyond Turkish.
- Translating app store listings (owned by the app repos).
- Translating legal pages for any project outside Dashze Labs.

## Dependencies
- Phase 05 routes and metadata.
- Native Turkish review.
- Decision on whether `dashze.com/tr/` is enough for Play Console or a separate `tr` policy URL is preferred (recommended: same page with `/tr/privacy/...`).

## Deliverables
- `/tr/` route tree mirroring the English tree.
- Updated language switcher and hreflang.
- Turkish policy pages with effective date parity.
- Sitemap alternates.
- Native-review sign-off note in `docs/content-sources.md`.

## Acceptance Criteria
- `/tr/` and every mirrored route return 200.
- Language switcher preserves the current page, not just the home page.
- `hreflang="tr"` and `hreflang="en"` are reciprocal; `x-default` points to English.
- No English leakage in Turkish chrome or policy body (except proper nouns/package IDs).
- Turkish legal text reviewed by a native speaker; no machine-translation artifacts.
- English routes unchanged and still canonical.
- Lighthouse Turkish home ≥ 95 across categories.

## Risks And Blockers
- **Risk:** legal translation changes meaning. **Mitigation:** native legal review; keep English as the authoritative version and say so.
- **Risk:** duplicate content penalties. **Mitigation:** correct hreflang + canonical per locale.
- **Risk:** scope creep into full i18n for future apps. **Mitigation:** centralize strings in typed dictionaries now; add languages later.

## Exit Criteria
- Turkish users can read the landing page and policies end-to-end.
- The English site remains the default and is unaffected.
