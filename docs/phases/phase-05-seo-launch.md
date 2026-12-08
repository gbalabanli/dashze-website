# Phase 05: SEO, Accessibility, Performance, Deploy, Cloudflare Launch

## Phase Metadata
- Status: In Progress (live over HTTPS via Cloudflare; email routing pending)
- Last Updated: 2026-12-07
- Duration Target: 1–2 sessions
- Related Master Plan: [../master_plan.md](../master_plan.md)

## Objective
Turn the finished local site into a live production site on `https://dashze.com`: complete metadata and structured data, pass quality gates, deploy through GitHub Actions to GitHub Pages, and cut DNS over in Cloudflare without breaking TLS.

## Entry Criteria
- Phase 04 complete: all routes and legal copy frozen.
- GitHub CLI authenticated, or the owner is ready to create the repo manually.
- Cloudflare access available for `dashze.com` (dashboard or API token).
- `support@dashze.com` mailbox verified or explicitly deferred.

## In Scope

### SEO and metadata
- Per-page `<title>`, meta description, canonical, OG title/description/image/url, Twitter card.
- `og:image` 1200×630 PNG generated for the home page and reused for app/legal pages with page-specific alt.
- JSON-LD:
  - `Organization` on home (`Dashze Labs`, alternateName `Dashze`, url, logo, email, address).
  - `SoftwareApplication` on Posture Plus (`HealthApplication`, operatingSystem `Android`, publisher `Dashze Labs`).
- `@astrojs/sitemap` with `site: https://dashze.com`.
- `robots.txt` with `Sitemap: https://dashze.com/sitemap-index.xml`.
- Custom 404 page with links back to home/apps/privacy.
- `lang="en"`, `theme-color`, favicon/apple-touch links.

### Quality
- Accessibility pass: landmarks, skip link, heading order, labels, `alt` text, focus-visible, contrast.
- Performance pass: image dimensions, `loading`, `decoding`, CSS minification, no render-blocking third parties.
- Responsive pass: 1440, 1024, 768, 390, 360 px; mobile nav; legal tables.
- Link check: every internal link and asset 200; external links correct.
- Print styles for legal pages.
- Reduced-motion and forced-colors sanity check.

### Deploy
- Create repo `<owner>/dashze-website` (public) if not already created; push `main`.
- Enable Pages with `build_type=workflow`; set custom domain `dashze.com`.
- Confirm Actions run is green and the Pages artifact contains `dist/`.
- Cloudflare DNS:
  - Apex A records → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` (DNS only).
  - Apex AAAA records → `2606:50c0:8000::153` … `::8003::153` (DNS only).
  - `www` → proxied 301 to `https://dashze.com/$1` (Single Redirect, preserve query).
  - Remove/replace the current broken origin record causing the 525.
- Enforce HTTPS at the edge (Cloudflare Always Use HTTPS), or in GitHub Pages if its certificate is used.
- Optional: `dashze.com` → `www` canonical decision (plan: apex canonical, www redirects to apex).
- Support mailbox `support@dashze.com` in the existing Outlook provider; no MX migration needed.

### Verification
- `curl -sI https://dashze.com/` → 200.
- `curl -sI https://www.dashze.com/` → single 301 to apex.
- `dig +short A dashze.com` → GitHub Pages IPs.
- All 8 routes 200 over HTTPS.
- Lighthouse desktop on `/`, `/apps/posture-plus/`, `/privacy/posture-plus/`: Performance ≥ 95, A11y ≥ 95, BP ≥ 95, SEO ≥ 95.
- Playwright at 1440/390: no console errors, no failed requests, no overflow.
- Sitemap contains every canonical URL and no 404s.
- No secrets in git; `.env` absent.

## Out Of Scope
- Turkish routes (Phase 06).
- Cloudflare Workers/Pages migration (GitHub Pages is the chosen host).
- Uptime monitoring, analytics, search-console submission (can be added after launch).
- App store submission.

## Dependencies
- Phase 04 content freeze.
- GitHub repo creation and Pages permissions.
- Cloudflare DNS control.
- Domain registrar is already pointing nameservers at Cloudflare (assumed).

## Deliverables
- Live `https://dashze.com` with valid TLS.
- Green GitHub Actions deploy.
- `docs/launch/cloudflare-dns.md` executed and annotated with actual record IDs/results (no secrets).
- Launch verification log in the phase progress snapshot.
- `robots.txt`, sitemap, OG image, JSON-LD in production.

## Acceptance Criteria
- `https://dashze.com/` returns 200 with the production build (not a placeholder).
- Apex resolves only to GitHub Pages IPs; no Cloudflare proxy on apex.
- `www` returns exactly one 301 to the apex, preserving path/query.
- HTTPS is enforced; certificate is valid for `dashze.com` and `www`.
- Every route in the sitemap returns 200.
- Lighthouse targets met on the three sampled routes.
- Zero third-party runtime requests on `/` (check DevTools Network).
- No mixed content warnings.
- `support@dashze.com` receives a test email (if the mailbox was in scope for this phase).
- Rollback path documented (revert commit → Actions redeploy; DNS unchanged).

## Progress Snapshot
### Delivered So Far
- Per-page title/description/canonical/OG/Twitter metadata; OG image 1200×630.
- JSON-LD `Organization` + `WebSite` on home; `SoftwareApplication` on the Posture Plus page.
- `@astrojs/sitemap` output with all 7 indexable routes; `robots.txt` points at `sitemap-index.xml`; custom 404.
- Mobile/desktop QA at 360/390/433/1440/1600 px; 0 horizontal overflow; 0 broken images; 0 console errors.
- Internal link crawl: all 200. Cross-page anchors verified. External links: all 200.
- Lighthouse desktop: home **100/100/100/100**, privacy **100/100/100/100**, app **99/100/100/100**.
- `.github/workflows/deploy.yml` ready; `public/CNAME` = `dashze.com`.
- GitHub repo `<owner>/dashze-website` created (public); Pages enabled with workflow builds; `cname=dashze.com`; runs `47810295285` and `47813867767` green.
- Cloudflare apex A/AAAA records applied and proxied behind Universal SSL (SSL mode Full); Always Use HTTPS on; `https://dashze.com/` returns 200, `https://www.dashze.com/` returns 301 to the apex, and all 8 routes return 200.
- GitHub's own Pages certificate was not issued in the launch window, so Cloudflare terminates TLS. The DNS-only + GitHub certificate path is documented as section 3b in the runbook.
- Live Lighthouse: **100 / 100 / 100 / 100** after the illustrated hero and WebP/frame polish (99 after the first illustrated pass). Cloudflare email obfuscation, Browser Integrity Check, and Bot Fight Mode were disabled because they injected scripts into the no-JS page; cache purged and re-tested.
- Full evidence in [`../launch/verification.md`](../launch/verification.md).

### Known Gaps / Deferred Items
- Confirm `support@dashze.com` receives mail (existing Outlook MX records are in place).
- Optional: switch the apex to DNS-only and use GitHub's certificate + Full (strict) when it is available.
- `support@dashze.com` mailbox verified.
- Live route/Lighthouse re-check and Play Console URL handoff.
- Search Console verification and sitemap submission.
- Analytics decision (currently intentionally none).
- Turkish site (Phase 06).

## Risks And Blockers
- **Risk:** Cloudflare “Full” SSL does not validate the origin certificate. **Mitigation:** the origin is GitHub Pages; if GitHub later issues a `dashze.com` certificate, switch the apex to DNS-only and use Full (strict).
- **Risk:** existing 525 record persists and confuses verification. **Mitigation:** delete conflicting A/AAAA/CNAME records for `@` before adding Pages records; wait for propagation; verify with `dig` from two resolvers.
- **Risk:** GitHub Pages Free requires a public repo. **Mitigation:** keep repo public or upgrade plan.
- **Risk:** stale CDN cache shows old content. **Mitigation:** Cloudflare cache purge after deploy; verify with a cache-busting query and `curl -H 'Cache-Control: no-cache'`.
- **Risk:** legal pages get indexed with an old effective date. **Mitigation:** bump effective date only on material changes; include `dateModified` in JSON-LD.

## Exit Criteria
- Production is live and verified; the project can move to maintenance.
- Play Console privacy URLs are handed off with the final live URLs.
