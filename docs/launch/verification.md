# Local Verification Log

Date: 2026-12-07
Environment: Windows 11 · Node v24.11.0 · npm 11.6.1 · Astro 7.4.14 · Chromium via Lighthouse
Preview: `astro preview` at `http://localhost:4400` (served from `dist/`)

## Build

`npm run build` → **8 pages built**, exit 0.

```
/404.html
/apps/posture-plus/index.html
/apps/index.html
/privacy/posture-plus/index.html
/privacy/index.html
/support/index.html
/terms/index.html
/index.html
```

Only CSS is emitted under `dist/_astro/` (≈31 KB). No client JavaScript bundle. The only
`<script>` tags are `application/ld+json`.

## Routes and links

- All 8 routes return **200** on the local preview.
- All internal `href` targets crawled from every page return **200**:
  `/`, `/apps/`, `/apps/posture-plus/`, `/privacy/`, `/privacy/posture-plus/`,
  `/support/`, `/terms/`.
- Cross-page anchors verified: `/apps/#business`, `/apps/#games`, `/apps/#fitness`,
  `/#studio`, `/#principles`.
- External links checked with `curl -L` (all **200**):
  Google privacy, GitHub privacy statement, Cloudflare privacy policy.
- Routes for projects outside Dashze Labs are intentionally absent. No internal link points at them.

## Responsive / overflow

Measured `document.documentElement.scrollWidth - clientWidth` at **360 px** and **390 px**
for every route: **0 px** on all pages.

- Home mobile nav collapses to logo + CTA + `<details>` menu; menu opens without JS.
- Legal tables scroll inside `.table-wrap` rather than widening the page.
- Posture Plus gallery scrolls horizontally with `scroll-snap`; keyboard focusable.

## Images and console

- After forcing all images to eager load and scrolling, **0 broken images** across the app
  page and home.
- **0 console errors / 0 warnings** on every route.
- No failed network requests beyond static assets.

## Lighthouse (desktop, production preview)

| Route | Performance | Accessibility | Best Practices | SEO |
| --- | --- | --- | --- | --- |
| `/` (local) | **100** | **100** | **100** | **100** |
| `/privacy/posture-plus/` (local) | **100** | **100** | **100** | **100** |
| `/apps/posture-plus/` (local) | **99** | **100** | **100** | **100** |
| `/` (live, Cloudflare edge) | **100** | **100** | **100** | **100** |

The first live Lighthouse run scored 86 / 100 / 81 / 100 because Cloudflare injected
`email-decode.min.js` and a `challenge-platform` script. Email obfuscation, Browser Integrity
Check, and Bot Fight Mode were disabled; the cache was purged and the live run returned
100 / 100 / 100 / 100. The first illustrated hero pass scored 99 / 100 / 100 / 100; after the
WebP/frame polish the live run returned 100 / 100 / 100 / 100. The only `<script>` tags on the live
page are the two JSON-LD blocks.

Fix applied during QA: `--muted-2` darkened from `#6E7583` to `#667080` to bring 10.5 px
studio labels from 4.46:1 to a passing contrast ratio.

## Visual QA surface

- Playwright MCP Chromium, desktop 1440–1600 px and mobile 390/360 px.
- Screenshots captured for home, catalogue, Posture Plus, privacy, support, and 404.
- No overlap, clipping, or horizontal scroll observed after the catalogue and legal-table fixes.

## Deployment (2026-12-07)

- [x] Repo published: `https://github.com/<owner>/dashze-website` (public).
- [x] GitHub Pages enabled (`build_type=workflow`), custom domain `dashze.com`.
- [x] Actions runs `47810295285` and `47813867767` green.
- [x] Cloudflare apex A/AAAA records applied (DNS only); parked A records removed.
- [x] `https://www.dashze.com/` returns one 301 to `https://dashze.com/`.
- [x] `http://dashze.com/` serves the new build; all 8 routes return 200; `Dashze Labs` present and no unrelated app content.
- [x] Cloudflare Universal SSL active (SSL mode Full) and Always Use HTTPS on.
- [x] Live edge check: `https://dashze.com/` 200, `https://www.dashze.com/` 301 to the apex.
- [x] Live edge routes: all 8 return 200; `Dashze Labs` present; no unrelated app content.
- [x] Public support address is `support@dashze.com` across the site and policies.
- [x] Repository history is a single commit authored by **Dashze Labs**.
- [x] Live `mailto:support@dashze.com` links restored (email obfuscation off).
- [x] Live `robots.txt` serves the authored file, with `Sitemap: https://dashze.com/sitemap-index.xml`.
- [x] Live `sitemap-0.xml` lists the 7 canonical pages.
- [x] Live Lighthouse on the production domain: 100/100/100/100 after the WebP/frame polish.
- [ ] Confirm `support@dashze.com` receives mail (Outlook MX is already configured).

## Pending (Phase 05)

- [ ] Confirm the support inbox receives mail.
- [ ] Optional: switch the apex to DNS-only and use GitHub's certificate + Full (strict).
- [ ] Live route/Lighthouse re-check and Play Console URL handoff.
- [ ] Search Console verification and sitemap submission.
- [ ] Native Turkish review of the two “Türkçe özet” boxes.

## Known limitations

- The mobile legal tables are horizontally scrollable by design; they do not stack.
- The Posture Plus store CTA is intentionally disabled until the Play listing exists.
- Concept apps (Ledgerly, Deskflow, MoveDaily, Pocket Arcade) are labelled and have no store links.
- The local resolver may hold the old GitHub Pages IPs for up to their TTL. Use `--resolve` or flush
  DNS (admin) until the cache expires; fresh resolvers get the Cloudflare edge IPs.
- Cloudflare terminates TLS with SSL mode Full; the GitHub Pages origin certificate is not used.
