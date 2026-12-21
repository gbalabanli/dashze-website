# Dashze Website

Static brand site for **Dashze Labs**, an independent mobile app studio in İstanbul building apps
for work, play, and wellbeing.

- Canonical URL: **https://dashze.com** (live via Cloudflare + GitHub Pages)
- Featured app: **Posture Plus** (fitness, in release)
- Hosting: GitHub Pages · DNS/CDN: Cloudflare
- Stack: Astro static, no client framework, no analytics, no cookies.

## Routes

| Route | Purpose |
| --- | --- |
| `/` | Landing: hero, trust strip, featured app, categories, catalogue, principles, studio, privacy teaser, FAQ, contact |
| `/apps/` | Catalogue grouped by Business / Games / Fitness |
| `/apps/posture-plus/` | Posture Plus detail, real screenshots, privacy link |
| `/apps/milesaver/` | MileSaver detail (manual business mileage log), real screenshots, privacy link |
| `/apps/simple-invoice-maker/` | Billing & Simple Invoice Maker detail (PDF proforma invoices), real screenshots, privacy link |
| `/privacy/` | Master privacy policy for Dashze Labs and its apps |
| `/privacy/posture-plus/` | Standalone policy for Posture Plus (Play Console) |
| `/privacy/simple-invoice-maker/` | Standalone policy for Billing & Simple Invoice Maker (Play Console) |
| `/privacy/milesaver/` | Standalone policy for MileSaver (Play Console) |
| `/terms/` | Terms of use |
| `/terms/milesaver/` | App-specific terms for MileSaver (free plan, MileSaver Pro subscriptions, tax disclaimer) |
| `/privacy/milelog-ai/`, `/terms/milelog-ai/`, `/privacy/automile/`, `/terms/automile/`, `/apps/automile/` | Legacy redirects to `/privacy/milesaver/`, `/terms/milesaver/`, `/apps/milesaver/` |
| `/support/` | Support hub, data deletion steps, FAQ |
| `/404.html` | Custom not found page |

## Commands

```powershell
npm install
npm run dev        # local dev server
npm run build      # static build to dist/
npm run preview    # serve the production build
```

Do not run a dev/preview server in the foreground of an agent session; spawn it detached and verify
in a separate call.

## Assets

`tool/generate_assets.py` is idempotent. It generates the brand mark, favicon set, and OG image,
and copies/optimizes the real Posture Plus screenshots from the sibling repository:

- `../PosturePlanApp/store/play/`

Source artwork is read-only. Run:

```powershell
python tool\generate_assets.py
```

Requires Python 3.12 with Pillow installed.

The home hero uses three illustrated category mock screens. Their source is
`tool/hero_illustrated.html`; capture them with:

```powershell
python tool\capture_hero_illustrated.py
```

Requires Python Playwright + Pillow. The script writes WebP 1x/2x files plus a JPEG fallback;
the hero uses `decoding="sync"` so the rotated phones never flash.

## Deploy

Push to `main`; `.github/workflows/deploy.yml` builds with Astro and publishes `dist/` to GitHub
Pages. `public/CNAME` contains `dashze.com`.

DNS is managed in Cloudflare. The full runbook, including apex records, `www` redirect, TLS, and
verification commands, is in [`docs/launch/cloudflare-dns.md`](docs/launch/cloudflare-dns.md).

## Documentation

- [`docs/master_plan.md`](docs/master_plan.md) — scope, phases, gates, milestones
- [`docs/phases/`](docs/phases/) — phase plans
- [`docs/design/brand-system.md`](docs/design/brand-system.md) — palette, type, components
- [`docs/design/wireframes.md`](docs/design/wireframes.md) — page structure
- [`docs/content-sources.md`](docs/content-sources.md) — provenance for every factual claim
- [`docs/privacy/data-safety-matrix.md`](docs/privacy/data-safety-matrix.md) — Play Console answers
- [`docs/launch/cloudflare-dns.md`](docs/launch/cloudflare-dns.md) — launch runbook

## Play Console URLs

- Posture Plus: `https://dashze.com/privacy/posture-plus/`
- Billing & Simple Invoice Maker (`com.estimate.receipt.generator`): `https://dashze.com/privacy/simple-invoice-maker/`
- MileSaver (`com.dashze.mileagetracker`, version 1.0.1):
  - Privacy: `https://dashze.com/privacy/milesaver/`
  - Terms: `https://dashze.com/terms/milesaver/`
  - Data deletion steps: `https://dashze.com/support/#data-deletion`
  - Legacy `/privacy/milelog-ai/`, `/terms/milelog-ai/`, `/privacy/automile/`, `/terms/automile/`, and `/apps/automile/` redirect to the MileSaver pages
- Developer policy: `https://dashze.com/privacy/`
- Support email: `support@dashze.com`

## Boundaries

- No analytics, cookies, external fonts, or client-side tracking.
- No fake screenshots, ratings, download counts, or launch dates.
- Concept apps stay labelled **Concept** and have no store link.
- Do not commit secrets or Cloudflare tokens.
