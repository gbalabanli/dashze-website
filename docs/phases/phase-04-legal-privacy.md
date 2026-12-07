# Phase 04: Legal Pages — Privacy Policies, Terms, Support, Data-Safety Matrix

## Phase Metadata
- Status: Complete
- Last Updated: 2026-12-07
- Duration Target: 1–2 sessions
- Related Master Plan: [../master_plan.md](../master_plan.md)

## Objective
Publish Google Play–ready legal pages under the **Dashze Labs** developer name: one master policy, a standalone Posture Plus policy, terms of use, and a support page — each backed by an explicit data-safety answer matrix.

## Entry Criteria
- Phase 03 complete: Posture Plus page and app inventory frozen.
- Legal identity and contact details confirmed in `docs/content-sources.md`.
- Source-of-truth app privacy facts:
  - `../PosturePlanApp/store/play/listing/listing.md`
  - `../PosturePlanApp/.ai/ARCHITECTURE.md`
  - `../PosturePlanApp/README.md`

## In Scope
- `/privacy/` — master policy:
  - Who we are (**Dashze Labs**, İstanbul, Türkiye).
  - Scope: `dashze.com`, Posture Plus, and future Dashze Labs apps.
  - Plain-English summary.
  - App table: Posture Plus + future apps.
  - Common sections: data we do not collect, legal bases, sharing/processors, retention, rights, deletion, children, international transfers, security, website, changes, contact.
  - Short “Türkçe özet” box for Turkish users (marked for native review).
- `/privacy/posture-plus/` — standalone policy:
  - Local-only design; no account; no ads; no analytics; no crash-reporting SDK; no developer backend.
  - On-device data: Sembast DB, selected routine, saved routines, completion history, settings.
  - YouTube embedded player disclosure: `youtube-nocookie.com`, data Google may process (IP, device, playback), link to Google policy; video is optional and the written fallback works.
  - No health data collection; medical disclaimer.
  - Deletion: clear app data/uninstall; email for questions.
  - Play Console summary at the top (data collected: none by Dashze Labs; third-party video playback).
- `/terms/` — terms of use: acceptance, licence, store terms, acceptable use, no warranty, fitness/medical disclaimer, limitation of liability, governing law, contact.
- `/support/` — support hub: Posture Plus card, Dashze Labs studio/privacy card, bug-report checklist, deletion steps, FAQ.
- `docs/privacy/data-safety-matrix.md` — Play Console answers:
  - Data types, collected/shared, optional control, purpose, encryption, deletion.
  - “Not collected” list.
  - Copy-paste answers for the Data safety form.
- Shared `LegalLayout` component: policy sidebar/TOC, effective date, “plain English” callout, last-reviewed line, print styles.
- `PrivacyBadge` treatment on the app page (“Local-first”, “No ads”, “No account”).

## Out Of Scope
- Legal advice or jurisdiction-specific certification.
- Cookie banner (site sets no cookies).
- GDPR/CCPA representation beyond the standard rights language.
- Translated policies (Phase 06).
- Play Console submission itself.
- Any other project outside Dashze Labs.

## Dependencies
- Phase 03 app page for cross-links.
- `docs/content-sources.md` for legal identity, contact, and app facts.
- The owner must confirm `support@dashze.com` exists and receives mail before launch.

## Deliverables
- 4 legal/support routes: `/privacy/`, `/privacy/posture-plus/`, `/terms/`, `/support/`.
- `docs/privacy/data-safety-matrix.md` complete for Posture Plus.
- Effective date and “last reviewed” on every legal page.
- Print-friendly policy CSS.
- A short internal checklist for pasting URLs into Play Console.

## Acceptance Criteria
- Every policy names the app, package, effective date, data controller (**Dashze Labs**), and contact email.
- Posture Plus policy never claims “no data leaves the device” without the YouTube exception.
- Master policy’s app table matches the standalone policy.
- Terms include the fitness/medical disclaimer and “as is” language.
- Support page explains how to request deletion for Posture Plus.
- All legal pages are readable at 360 px; tables scroll or stack without overflow.
- No placeholder tokens like `[COMPANY]`, `TODO`, or `lorem` remain.
- `docs/privacy/data-safety-matrix.md` has a row for every data type declared on the Play listing.

## Progress Snapshot
### Delivered So Far
- `/privacy/` master policy: 18 sections + Türkçe özet, app table, summary callout, retention/rights/sharing coverage.
- `/privacy/posture-plus/` standalone policy: local-only storage table, YouTube disclosure, no-collection list, deletion steps, Türkçe özet, Play Console summary.
- `/terms/` with medical/fitness disclaimer, licence, acceptable use, warranty, liability, Türkiye governing law.
- `/support/` with Posture Plus card, Dashze Labs studio/privacy card, bug-report checklist, deletion steps, support FAQ.
- `docs/privacy/data-safety-matrix.md` complete for Posture Plus, including the YouTube decision (declare vs remove the player).
- Legal tables scroll inside the viewport on mobile; no page-level overflow.
- Lighthouse `/privacy/posture-plus/`: **100 / 100 / 100 / 100**.

### Known Gaps / Deferred Items
- Turkish translation and native review (Phase 06).
- Lawyer review (not planned; owner may request).
- Final confirmation that `support@dashze.com` receives mail before Play submission.
- English/Turkish summaries should be reviewed for legal accuracy with the app build at submission time.

## Risks And Blockers
- **Risk:** over-claiming “zero data” for Posture Plus. **Mitigation:** explicit YouTube section + data-safety answer.
- **Risk:** legal language becomes unreadable. **Mitigation:** plain-English summary first, details second; short paragraphs.
- **Risk:** policy URLs change later. **Mitigation:** stable routes, no query strings; keep redirects if renamed.
- **Risk:** developer name inconsistency between the policy and Play Console. **Mitigation:** use **Dashze Labs** everywhere and re-check before submission.

## Exit Criteria
- The Posture Plus policy URL is ready to paste into Google Play Console.
- The master policy is suitable as the developer-account policy.
- Phase 05 can add metadata without changing legal meaning.
