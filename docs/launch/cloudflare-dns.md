# Launch Runbook — GitHub Pages + Cloudflare for dashze.com

> Execute in order. Do not paste API tokens or account IDs into this file.
>
> **Final state applied 2026-12-07.** The ideal path (DNS-only apex + GitHub Pages certificate)
> was blocked because GitHub did not issue the certificate within the launch window. The site is
> live with Cloudflare's Universal SSL in front of GitHub Pages:
>
> - apex A/AAAA → GitHub Pages, **Proxied**
> - `www` CNAME → `<owner>.github.io`, **Proxied**
> - SSL/TLS mode **Full**, **Always Use HTTPS on**
> - `https://www.dashze.com/` → **301** → `https://dashze.com/`
>
> Section 3 documents the applied state. Section 3b keeps the original DNS-only path for later if
> the GitHub certificate is issued.

## 0. Pre-flight

- [ ] `dashze.com` nameservers point at Cloudflare.
- [ ] GitHub account has access to `<owner>` (or the chosen org).
- [ ] Cloudflare dashboard access to the `dashze.com` zone.
- [ ] `support@dashze.com` routing decision made (Cloudflare Email Routing recommended).
- [ ] Final build passes locally: `npm run build && npm run preview`.

## 1. Create the repository

```powershell
cd <workspace>\DashzeWebsite
git rev-parse --show-toplevel   # must print ...\DashzeWebsite
git init -b main
git add .
git commit -m "chore: initialize dashze website"
gh repo create <owner>/dashze-website --public --source . --remote origin --push
```

If the repo already exists, add the remote and push instead.

## 2. Enable GitHub Pages

```powershell
gh api -X POST repos/<owner>/dashze-website/pages -f build_type=workflow
gh api -X PUT  repos/<owner>/dashze-website/pages -f cname=dashze.com
```

- Pages source must be **GitHub Actions**, not a branch.
- The workflow `.github/workflows/deploy.yml` uploads `dist/`.
- Wait for the first green run:

```powershell
gh run list --workflow deploy.yml --limit 5
```

- The temporary `https://<owner>.github.io/dashze-website/` URL should serve the site.
  Note: `astro.config.mjs` uses `base: '/'` and a root CNAME, so the project-subpath URL may
  render unstyled until the custom domain is active. This is expected; verify on the custom domain.

## 3. Cloudflare DNS — applied state (2026-12-07)

In **Cloudflare → dashze.com → DNS → Records**:

1. Deleted the parked apex records (`15.197.148.33`, `3.33.130.190`) and the leftover Afternic
   `NS` records (`ns1.afternic.com`, `ns2.afternic.com`). Cloudflare then served its own
   `nicolas.ns.cloudflare.com` / `walk.ns.cloudflare.com` records automatically.
2. Added the GitHub Pages apex records, **Proxy status: Proxied (orange cloud)**:

| Type | Name | Value | Proxy |
| --- | --- | --- | --- |
| A | `@` | `185.199.108.153` | Proxied |
| A | `@` | `185.199.109.153` | Proxied |
| A | `@` | `185.199.110.153` | Proxied |
| A | `@` | `185.199.111.153` | Proxied |
| AAAA | `@` | `2606:50c0:8000::153` | Proxied |
| AAAA | `@` | `2606:50c0:8001::153` | Proxied |
| AAAA | `@` | `2606:50c0:8002::153` | Proxied |
| AAAA | `@` | `2606:50c0:8003::153` | Proxied |

3. Added `www` as a proxied CNAME to the Pages host:

| Type | Name | Value | Proxy |
| --- | --- | --- | --- |
| CNAME | `www` | `<owner>.github.io` | Proxied |

4. Set **SSL/TLS → Overview → Full** and **Edge Certificates → Always Use HTTPS → On**.
   Cloudflare's Universal SSL is active (`google` CA).

5. GitHub Pages keeps `cname=dashze.com`. GitHub's own certificate was not issued in time, so the
   public TLS certificate is Cloudflare's edge certificate. `https_enforced` on GitHub can stay
   false; Cloudflare handles the redirect.

6. Disable Cloudflare features that inject scripts into the HTML. They break the site's
   no-JavaScript/privacy promise and the Lighthouse score:

| Setting | Value | Why |
| --- | --- | --- |
| Email Address Obfuscation | **Off** | Removes `/cdn-cgi/l/email-protection` and `email-decode.min.js`; restores plain `mailto:` links. |
| Browser Integrity Check | **Off** | Avoids challenge scripts on a static public site. |
| Bot Fight Mode / Bot Management | **Off** (`fight_mode=false`, `enable_js=false`) | Removes `/cdn-cgi/challenge-platform/...` injection. |
| Managed robots.txt / Bot preferences | **Off** (`is_robots_txt_managed=false`, `bot_preference_sync_enabled=false`) | Serves the authored `robots.txt` without a Cloudflare AI-crawler preamble. |
| Rocket Loader | **Off** | Already off; keep it off for a no-JS site. |

After changing these, purge the Cloudflare cache and verify:

```powershell
$html = curl.exe -s --doh-url https://cloudflare-dns.com/dns-query https://dashze.com/
($html | Select-String -Pattern "<script" -AllMatches).Matches.Count   # should be 2 (JSON-LD)
$html -match "email-decode|challenge-platform|__cf_email__"             # should be False
```

> **Trade-off:** Cloudflare “Full” encrypts Cloudflare → GitHub Pages but does not validate the
> origin certificate. That is acceptable here because the origin is GitHub Pages. If GitHub later
> issues a `dashze.com` certificate, you can switch the apex back to **DNS only** and use
> **Full (strict)** for end-to-end validation.

### 3b. Alternative — DNS-only apex + GitHub certificate (not used)

If you prefer GitHub's certificate later, use this path instead:

1. Set the apex A/AAAA records to **DNS only (grey cloud)**.
2. Wait for `gh api repos/<owner>/dashze-website/pages` to show an approved certificate.
3. Enable HTTPS:

```powershell
gh api -X PUT repos/<owner>/dashze-website/pages -F https_enforced=true
```

4. In Cloudflare, switch **SSL/TLS → Full (strict)**.
5. Keep `www` proxied or add a Single Redirect for `www.dashze.com/*` → `https://dashze.com/$1`
   (301, preserve query).

## 4. Verify TLS and redirects

```powershell
# Use the current Cloudflare edge IP if local DNS still has the old GitHub IP cached.
$ip = "104.21.91.159"

curl.exe -sI --max-time 20 --resolve "dashze.com:443:$ip" https://dashze.com/          # 200
curl.exe -sI --max-time 20 --resolve "dashze.com:80:$ip" http://dashze.com/            # 301 -> https
curl.exe -sI --max-time 20 --resolve "www.dashze.com:443:$ip" https://www.dashze.com/  # 301 -> apex
```

> Local caches may hold the old GitHub Pages A records for up to their TTL. `ipconfig /flushdns`
> requires elevation. External resolvers (`1.1.1.1`, `8.8.8.8`) return the Cloudflare edge IPs;
> use `--resolve` for local verification until the cache expires.

## 5. Verify the redirect and routes

```powershell
$ip = "104.21.91.159"
curl.exe -sI --max-time 20 --resolve "www.dashze.com:443:$ip" https://www.dashze.com/
curl.exe -sI --max-time 20 --resolve "www.dashze.com:443:$ip" "https://www.dashze.com/apps/?x=1"
curl.exe -sI --max-time 20 --resolve "dashze.com:443:$ip" https://dashze.com/
curl.exe -sI --max-time 20 --resolve "dashze.com:443:$ip" https://dashze.com/apps/
curl.exe -sI --max-time 20 --resolve "dashze.com:443:$ip" https://dashze.com/apps/posture-plus/
curl.exe -sI --max-time 20 --resolve "dashze.com:443:$ip" https://dashze.com/privacy/
curl.exe -sI --max-time 20 --resolve "dashze.com:443:$ip" https://dashze.com/privacy/posture-plus/
curl.exe -sI --max-time 20 --resolve "dashze.com:443:$ip" https://dashze.com/terms/
curl.exe -sI --max-time 20 --resolve "dashze.com:443:$ip" https://dashze.com/support/
```

Expected: `www` = `301` to the apex; every other URL = `200`.

## 6. Support mailbox (support@dashze.com)

This zone currently uses Outlook MX (`dashze-com.mail.protection.outlook.com`). Do **not**
enable Cloudflare Email Routing without migrating email first — it replaces the MX/SPF setup.

1. Create or verify `support@dashze.com` in the existing Outlook/Microsoft 365 mailbox.
2. Send a test email from an external account and confirm delivery.
3. Optionally add `privacy@dashze.com` and `contact@dashze.com` as aliases in the same provider.

If you later decide to move email to Cloudflare Email Routing:

1. Confirm the Outlook mailbox is no longer needed.
2. Enable **Email → Email Routing** and verify the destination address.
3. Create `support@dashze.com` → destination and update the DNS MX/SPF records.
4. Re-test before removing the old mailbox.

## 7. Cache and stale content

```powershell
# Cloudflare purge (dashboard): Caching → Configuration → Purge Everything
curl.exe -s --max-time 20 -H "Cache-Control: no-cache" https://dashze.com/ | Select-String "Dashze"
```

If a deploy looks stale, check the Actions run SHA against `git log -1` before purging.

## 8. Rollback

- **Content:** revert the offending commit on `main`; Actions redeploys automatically.
- **DNS:** keep the previous records in a note before deleting. Restoring the old origin will
  bring back the 525, so only do this if Pages is unavailable.
- **TLS:** the live site uses Cloudflare Universal SSL with SSL mode **Full**. If you switch the
  apex to DNS-only for a GitHub certificate, wait for the certificate before changing SSL mode.
  Do not enable **Full (strict)** until the origin certificate matches `dashze.com`.

## 9. Handoff for Google Play

Paste these into Play Console:

- Posture Plus → Privacy policy: `https://dashze.com/privacy/posture-plus/`
- Developer-level policy: `https://dashze.com/privacy/`
- Support email: `support@dashze.com`
- Website: `https://dashze.com`

## 10. Launch checklist

- [ ] Actions run green; artifact contains `dist/index.html`.
- [x] Apex resolves to Cloudflare edge IPs (proxied A + AAAA) for fresh resolvers.
- [x] `https://dashze.com/` returns 200 with the production build.
- [x] `https://www.dashze.com/` returns a 301 to the apex.
- [x] HTTP → HTTPS redirect active (Always Use HTTPS).
- [x] Cloudflare Universal SSL active; SSL mode Full.
- [x] All 8 routes return 200.
- [x] `robots.txt` and `sitemap-index.xml` resolve.
- [x] No third-party runtime requests on `/`.
- [ ] Lighthouse targets re-checked on the live domain (local build already passes).
- [ ] `support@dashze.com` receives a test email.
- [ ] No secrets in `git log` or the working tree.
