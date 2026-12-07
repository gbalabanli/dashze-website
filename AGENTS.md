name: Dashze Website
version: 0.1.0
description: Astro static brand site for Dashze Labs, the studio behind Posture Plus and future apps.

startup:
  - npm install
  - npm run dev

quality:
  - npm run build
  - npm run preview

structure:
  src/pages: Routes (home, apps, privacy, terms, support, 404)
  src/components: Shared sections and cards
  src/layouts: Base document shell
  src/lib: Site constants and typed app inventory
  src/styles: Tokens, base reset, components
  public/apps: Real Posture Plus icon and screenshots (read-only copies)
  docs: Master plan, phase plans, brand system, content sources, data-safety matrix
  tool/generate_assets.py: Idempotent brand + screenshot asset generator

rules:
  - Use "Dashze Labs" as the studio/developer name and "Dashze" as the short brand.
  - Keep app data in src/lib/apps.ts; do not duplicate app facts in pages.
  - Real screenshots only; never composite fake app UI.
  - Concept apps must keep the Concept badge and no store link.
  - No analytics, cookies, external fonts, or client-side tracking.
  - No secrets; Cloudflare tokens stay in the environment.
  - Update docs/content-sources.md when a factual claim changes.
