# Dashze Page Wireframes

> Low-fidelity structure for each route. Content order is final unless a phase doc says otherwise.
> `[wrap]` = 1200 px container. Mobile stacks every multi-column block.

## `/` — Home

```
┌──────────────────────────────────────────────────────────────────────┐
│ HEADER  mark+wordmark   Apps  Studio  Privacy  Support   [See apps]  │
├──────────────────────────────────────────────────────────────────────┤
│ HERO (paper + violet/mint blobs)                                     │
│ ┌───────────────────────────┐   ┌──────────────────────────────────┐ │
│ │ ● Independent studio·IST  │   │        ┌────────┐                │ │
│ │ Small apps.               │   │   ┌────┤ phone  ├────┐           │ │
│ │ Serious craft.            │   │   │    │ poster │    │           │ │
│ │ [lede 2 lines]            │   │   │ └──┤        ├──┘ │           │ │
│ │ [Explore apps] [Privacy]  │   │   │    └────────┘    │           │ │
│ │ mono: local-first · no ads│   │   └──────────────────┘           │ │
│ └───────────────────────────┘   │   floating chips: Fitness Games  │ │
│                                 └──────────────────────────────────┘ │
├──────────────────────────────────────────────────────────────────────┤
│ TRUST STRIP  Local-first · No ad SDKs · No account walls · İstanbul  │
├──────────────────────────────────────────────────────────────────────┤
│ FEATURED APP (alt band, 2-col)                                       │
│ ┌──────────────────────┐   Posture Plus        [Coming soon]         │
│ │  real screenshot     │   Daily posture routines for a straighter…  │
│ │  in CSS device       │   [8 programs] [33 exercises] [EN/TR]       │
│ └──────────────────────┘   [View Posture Plus →]                     │
├──────────────────────────────────────────────────────────────────────┤
│ CATEGORIES  “Three kinds of useful.”                                  │
│ ┌ Business ─────┐ ┌ Games ────────┐ ┌ Fitness ──────┐                │
│ │ blue accent   │ │ orange accent │ │ green accent  │                │
│ │ 2 concepts    │ │ 1 concept     │ │ 1 coming soon │                │
│ └───────────────┘ └───────────────┘ └───────────────┘                │
├──────────────────────────────────────────────────────────────────────┤
│ CATALOGUE (alt band)  “Apps in the wild.”        [All apps →]        │
│ ┌ Posture Plus ┐ ┌ Ledgerly ┐ ┌ Deskflow ┐ ┌ MoveDaily ┐             │
│ │ icon  status │ │ Concept  │ │ Concept  │ │ Concept   │             │
│ │ one-liner    │ │ one-liner │ │ one-liner│ │ one-liner │             │
│ └──────────────┘ └──────────┘ └──────────┘ └───────────┘             │
│ ┌ Pocket Arcade ┐ ┌ More in the workshop ┐                           │
│ │ Concept       │ │ link to /apps/        │                           │
├──────────────────────────────────────────────────────────────────────┤
│ PRINCIPLES  “How we build.”                                          │
│ 01 Local-first   02 One job done well   03 Calm by default           │
│ 04 Honest privacy                                                    │
├──────────────────────────────────────────────────────────────────────┤
│ STUDIO (alt band, 2-col)                                             │
│ “A small studio in İstanbul.”     [paragraph] [3 facts: apps, cats]  │
├──────────────────────────────────────────────────────────────────────┤
│ PRIVACY TEASER  “The policy is short. On purpose.”  [Read policy →]  │
├──────────────────────────────────────────────────────────────────────┤
│ FAQ  6 rows, <details> accordions                                    │
├──────────────────────────────────────────────────────────────────────┤
│ FINAL CTA  “Have an idea, a bug, or a question?”  [Email us]         │
├──────────────────────────────────────────────────────────────────────┤
│ FOOTER  Apps | Studio | Legal | Contact   © 2026 Dashze              │
└──────────────────────────────────────────────────────────────────────┘
```

## `/apps/` — Catalogue

```
HEADER
─────────────────────────────────────────────
H1 “Every Dashze app, in one place.”
Lede + filter bar: [All] [Business] [Games] [Fitness]
─────────────────────────────────────────────
IN RELEASE
  [Posture Plus card — green accent — Coming soon]
CONCEPTS (intro: “Working names we are exploring.”)
  [Business concept] [Business concept] [Fitness concept]
  [Games concept] + “Games in the workshop” note
─────────────────────────────────────────────
CTA band: “Building something in one of these spaces?” [Email us]
FOOTER
```

## `/apps/posture-plus/` — App Detail

```
HEADER
crumb: Home / Apps / Posture Plus
┌──────────────────────────────────────────────────────┐
│ [icon 88]  Posture Plus            [Coming soon]     │
│            Daily posture and mobility routines …     │
│            [Disabled: Coming soon to Google Play]    │
│            [Read privacy policy]                     │
│  chips: 8 programs · 9 routines · 33 exercises       │
│  ┌──────────── feature screenshot (real) ──────────┐ │
└──────────────────────────────────────────────────────┘
GALLERY  horizontal scroll-snap, 6 real screenshots
─────────────────────────────────────────────
H2 “What’s inside”
  [8 programs] [9 routines] [33 exercises] [5–25 min]
  [EN/TR UI] [Local progress] [Tick-gated player] [Video fallback]
─────────────────────────────────────────────
H2 “How it works”   1 Choose  2 Preview  3 Move at your pace
─────────────────────────────────────────────
PRIVACY CARD (mint tint)
  “Your progress stays on your phone.”
  No account · No ads · No analytics
  “Some exercises use a YouTube embed…” [policy]
─────────────────────────────────────────────
H2 “Who it’s for”  3 short personas
─────────────────────────────────────────────
DISCLAIMER (amber tint)  not medical advice
─────────────────────────────────────────────
SUPPORT CARD  Email us about Posture Plus
FOOTER
```

## `/privacy/` — Master Policy

```
HEADER
crumb: Home / Privacy
H1 Privacy at Dashze Labs
Lede: “Short policies, visible controls, no advertising.”
Effective date · Last reviewed
┌─ SUMMARY CALLOUT (accent soft) ─────────────────────┐
│ No accounts. No ads. Local-first by default.        │
│ One app, one policy, one plain-English index.       │
└─────────────────────────────────────────────────────┘
H2 “Apps covered”
TABLE: App | Package | What leaves the device | Policy
  Posture Plus | com.dashze.postureplan | video playback only | link
  Future apps | — | documented before release | —
─────────────────────────────────────────────
2-COL: sticky TOC | prose sections 1–18
  1 Who we are
  2 Summary
  3 Information we collect
  4 What we do not collect
  5 How we use information
  6 Legal bases
  7 Sharing and processors
  8 Retention
  9 Your rights
  10 Data deletion
  11 Children
  12 International transfers
  13 Security
  14 This website
  15 Changes
  16 Contact
FOOTER
```

## `/privacy/posture-plus/` — Standalone Policy

Same `LegalLayout` as master, with a “Posture Plus” app header card and a
Play Console callout: “Paste this URL into Play Console → App content → Privacy policy.”

Sections:
1. Who we are / scope (package, effective date)
2. The short version (local-only, no account, no ads)
3. What stays on your phone (table)
4. Video playback and YouTube (third-party disclosure)
5. What we do not collect
6. How we use information
7. Sharing and processors
8. Retention
9. Your rights
10. Data deletion
11. Children
12. International transfers
13. Security
14. Changes
15. Contact
16. Türkçe özet (short box)

## `/terms/`

```
H1 Terms of Use
Effective date
SUMMARY: use the apps lawfully; apps are provided as-is.
1 Acceptance
2 Licence
3 App store terms
4 Acceptable use
5 Fitness and medical disclaimer
6 Availability and changes
7 Intellectual property
8 No warranty
9 Limitation of liability
10 Governing law
11 Contact
```

## `/support/`

```
H1 Support
Lede: “Tell us what happened. We read every email.”
[Email support@dashze.com]  response target: 2 business days
─────────────────────────────────────────────
App support cards:
  Posture Plus — progress, video, routines, data deletion
  Dashze Labs — studio, privacy, partnerships
─────────────────────────────────────────────
H2 “Before you email”  4 checks
H2 “Data deletion”     per-app steps
H2 “Report a bug”      what to include
FAQ 4 rows
FOOTER
```

## `/404`

```
mark + “404”
H1 “This page took a rest day.”
Lede + [Back home] [Browse apps] [Privacy]
```
