# Content Sources & Provenance

> Every factual claim on dashze.com must trace to a source here. Update this file in the same
> change that alters a claim. Placeholders are explicitly marked and must be resolved before launch.

Last reviewed: 2026-12-15

## 1. Brand & legal

| Fact | Value used | Source | Status |
| --- | --- | --- | --- |
| Studio / developer name | **Dashze Labs** | User decision 2026-12-07 | Confirmed |
| Short brand | Dashze (wordmark lowercase `dashze`) | User decision 2026-12-07 | Confirmed |
| Address | Aydınevler Mahallesi 32/3, 34854 İstanbul (Anadolu), Türkiye | Owner-provided studio address | Confirm before Play submission |
| Support email | support@dashze.com | Studio mailbox; Outlook MX already configured | **Verify mailbox before Play submission** |
| Support response target | 2 business days | Studio policy | Confirmed |
| Domain | https://dashze.com | User | Confirmed |
| Location line | İstanbul, Türkiye | Studio | Confirmed |

> “Dashze Labs” is the public trade/developer name used on the website and in Google Play. Keep it
> consistent across the Play Console developer name, the privacy policy, and the support email.
> If a separate legal entity is registered later, update the policy and the Play payments profile
> together.

## 2. Posture Plus

| Claim | Value | Source |
| --- | --- | --- |
| Display name | Posture Plus | `PosturePlanApp/store/play/listing/listing.md` |
| Package | `com.dashze.postureplan` | `PosturePlanApp/android/app/build.gradle.kts`; `store/play/manifest.json` |
| Status | Code complete; release signing/AAB/Play submission outstanding | `PosturePlanApp/AGENTS.md`; `docs/master_plan.md` |
| Programs / routines / exercises | 8 / 9 / 33 | Play listing; `assets/data/content.json` |
| Session lengths | 5, 10, 15, 18, 20, 25 minutes | Play listing |
| Languages | English and Turkish, system-locale | Play listing; `lib/l10n/` |
| Progress storage | On-device only (Sembast; Android app-private, web IndexedDB) | `README.md`; `.ai/ARCHITECTURE.md` |
| Accounts | None | `README.md`; architecture |
| Ads / analytics / crash reporting / payments / notifications | None | `.ai/ARCHITECTURE.md` §Key Conventions |
| Video | YouTube embeds with privacy-enhanced host; written step fallback | `.ai/ARCHITECTURE.md`; `lib/features/player/video/youtube_video_playback.dart` |
| Player rule | Timer never auto-advances; tick marks completion | `AGENTS.md`; architecture |
| Medical disclaimer | “Not medical diagnosis, treatment, or a substitute for professional health advice…” | Play listing (paraphrase in UI, verbatim intent in policy) |
| Store URL | Not live yet | Play listing note; no public listing found |
| Turkish-first | Turkish is the primary Play language | `store/play/README.md` |

### Posture Plus assets
| Asset | Destination | Source |
| --- | --- | --- |
| 512 icon | `public/apps/posture-plus/icon.png` | `PosturePlanApp/store/play/icon/play-icon-512.png` |
| Feature graphic | `public/apps/posture-plus/feature.png` | `PosturePlanApp/store/play/graphics/feature-1024x500.png` |
| Screenshot 01 Today | `public/apps/posture-plus/screens/01-today.jpg` | `store/play/screenshots/en/phone-01-today.png` |
| Screenshot 02 Player | `.../02-player.jpg` | `store/play/screenshots/en/phone-02-player-playing.png` |
| Screenshot 03 Tick | `.../03-tick.jpg` | `store/play/screenshots/en/phone-03-player-tick.png` |
| Screenshot 04 Drawer | `.../04-drawer.jpg` | `store/play/screenshots/en/phone-04-drawer.png` |
| Screenshot 05 Progress | `.../05-progress.jpg` | `store/play/screenshots/en/phone-05-progress.png` |
| Screenshot 06 Preview | `.../06-preview.jpg` | `store/play/screenshots/en/phone-06-preview.png` |

> `tool/generate_assets.py` converts the PNG captures to 540×960 progressive JPEGs (quality 82)
> so the app pages stay light. The original Play-pack PNGs remain untouched in the app repo.

## 2b. Billing & Simple Invoice Maker

| Claim | Value | Source |
| --- | --- | --- |
| Display name (Play) | Billing & Simple Invoice Maker (published on Google Play as Proforma Invoice Maker) | `InvoiceAppMVP_v1/store/privacy-policy.md`; app listing context |
| Package | `com.estimate.receipt.generator` | `InvoiceAppMVP_v1/store/privacy-policy.md`; `app.json` |
| Policy effective date | 15 December 2026 | `InvoiceAppMVP_v1/store/privacy-policy.md` |
| Standalone policy URL | `https://dashze.com/privacy/simple-invoice-maker/` | This site |
| Policy source | Migrated from `InvoiceAppMVP_v1/store/privacy-policy.md` (HTML copy: `store/hosting/privacy-policy.html`) | InvoiceApp repo |
| Contact email | support@dashze.com | Replaced the InvoiceApp source Gmail contact with the studio mailbox per studio decision |
| Local storage | Business profile, invoices, app preferences, sequential numbering counters, in app local storage; not uploaded, synced, or backed up by the app | `InvoiceAppMVP_v1/store/privacy-policy.md` |
| Telemetry | Firebase Analytics (usage events, app/device/OS info, language/region, installation/device identifier, may include Android advertising identifier where available) and Firebase Crashlytics (crash traces, device state, app/OS version, diagnostic breadcrumbs) | `InvoiceAppMVP_v1/store/privacy-policy.md` |
| No invoice content to servers | Invoice text, amounts, client names, tax IDs, and payment details are never sent to Firebase or any server | `InvoiceAppMVP_v1/store/privacy-policy.md` |
| Advertising / sale | Telemetry not used for advertising or profiling; no sale of data; no ad networks or data brokers | `InvoiceAppMVP_v1/store/privacy-policy.md` |
| Third party | Google Firebase (Google Analytics for Firebase and Firebase Crashlytics); HTTPS/TLS; https://firebase.google.com/support/privacy | `InvoiceAppMVP_v1/store/privacy-policy.md` |
| Permissions | No runtime permissions; Android network permission only for Firebase Analytics/Crashlytics transmission | `InvoiceAppMVP_v1/store/privacy-policy.md` |
| Offline behavior | Invoice creation, calculation, and PDF export work without a network connection | `InvoiceAppMVP_v1/store/privacy-policy.md` |
| Printing/sharing | Generated HTML handed to device browser or OS print/save dialog; app does not send the document | `InvoiceAppMVP_v1/store/privacy-policy.md` |
| Region/language | Device region/language preselects Canada (default), US, UK, Germany, or France; unsupported locales fall back to Canada English (`en-CA`); override in Settings | `InvoiceAppMVP_v1/store/privacy-policy.md`; `InvoiceAppMVP_v1/AGENTS.md` |
| Children | Business tool, not directed to children | `InvoiceAppMVP_v1/store/privacy-policy.md` |

### Billing & Simple Invoice Maker assets
| Asset | Destination | Source |
| --- | --- | --- |
| 512 icon | `public/apps/simple-invoice-maker/icon.png` | `InvoiceAppMVP_v1/store/assets/icon-512.png` |

## 3. Concept apps (placeholders)

These are working names for the landing page. They are **not** announced products and must always
carry a **Concept** badge. No store links, dates, screenshots, or metrics.

| Working name | Category | One-liner | Status |
| --- | --- | --- | --- |
| Ledgerly | Business | Invoices, expenses, and the paperwork in between. | Concept |
| Deskflow | Business | A calm task board for small teams. | Concept |
| MoveDaily | Fitness | Two-minute mobility breaks for desk days. | Concept |
| Pocket Arcade | Games | Quick offline rounds for a two-minute break. | Concept |

Replace or remove them when real apps exist. Keep the `Concept` status in `src/lib/apps.ts` so the
UI never presents them as live.

## 3b. Hero mock screens

The three home hero screens are illustrative UI mockups generated from `tool/hero_illustrated.html`:

| Screen | Content | Note |
| --- | --- | --- |
| Business | Workspace dashboard, fictional invoice rows, revenue chart | Not a real app capture |
| Games | Arcade lobby, generic game names, daily challenge | Not a real app capture |
| Wellbeing | Daily routine, streak, exercise list | Not a real app capture |

They exist to show the three categories in the brand's visual language. They must not be described
as live app screenshots or used as evidence that those apps exist. The hero visual is `aria-hidden`.

## 4. Site claims

| Claim | Basis | Notes |
| --- | --- | --- |
| “No ad SDKs” | Neither Posture Plus nor Billing & Simple Invoice Maker bundles ads or an ad SDK | True for current apps; keep it true or update the line |
| “No account walls” | Posture Plus has no accounts | True |
| “Local-first by default” | App content stays on device in both apps | True with documented exceptions: Posture Plus optional YouTube playback and Billing & Simple Invoice Maker Firebase telemetry |
| “No cookies, no trackers” (site) | This site ships no analytics/JS | Keep true; do not add analytics without updating the policy |
| “Built in İstanbul” | Studio location | True |
| “Independent studio” | Owner-operated | True |
| Counts (8 programs, 9 routines, 33 exercises) | App sources above | Keep in sync with app releases |
| “1 app in release” | Posture Plus in release prep | Do not say “live” until the Play listing exists |

## 5. Placeholders to resolve before launch

- [ ] Create `support@dashze.com` via Cloudflare Email Routing and forward to the owner inbox.
- [ ] Confirm the public trade-name line: “Dashze Labs” and the studio address.
- [ ] Confirm whether the full street address should appear on dashze.com or only “İstanbul, Türkiye”.
- [ ] Confirm the GitHub repo name/visibility.
- [ ] Confirm the Google Play developer account name is **Dashze Labs** (or that the store listing will use it).
- [ ] Replace or remove the concept app names when real apps exist.
- [ ] Add the Posture Plus Play URL when the listing is live.
- [ ] Native Turkish review of the two “Türkçe özet” boxes.
- [ ] Add real screenshots for any concept app that becomes real.

## 6. Content rules

- No invented ratings, review counts, download counts, awards, funding, or certifications.
- No “featured by” or press logos without permission.
- No claims that an app is “free” unless the store listing confirms it.
- No absolute privacy claim (“we collect nothing”) when a third-party embed or SDK exists.
- Every number on the site must appear in this file with a source.
- Screenshots must be real app captures, never composited marketing frames.
- Do not mention projects outside Dashze Labs on this site.
