# Content Sources & Provenance

> Every factual claim on dashze.com must trace to a source here. Update this file in the same
> change that alters a claim. Placeholders are explicitly marked and must be resolved before launch.

Last reviewed: 2026-12-21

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
| Catalogue listing | Business app listed at `/apps/simple-invoice-maker/` with status Coming soon (Google Play listing in review, not yet live); no store link until published | `InvoiceAppMVP_v1/docs/plan/PLAY_RELEASE.md`; `InvoiceAppMVP_v1/store/listing/en-ca.md` |
| Regions / currencies / languages | Canada (default) / US / UK / Germany / France; CAD / USD / GBP / EUR (snapshotted per invoice, no conversion); English (Canada default), German, French | `InvoiceAppMVP_v1/store/listing/en-ca.md`; `InvoiceAppMVP_v1/src/services/locale/regions.ts` |
| Numbering | Sequential per region and year (`PRO-2026-0001`, `INV-…`, `RE-…`, `FA-…`); monotonic, never reused | `InvoiceAppMVP_v1/src/services/locale/regions.ts`; `InvoiceAppMVP_v1/src/services/numbering/index.ts` |
| PDF / disclaimer | Same PDF layout reused as proforma invoice, quote/estimate, and receipt record; documents are informational/proforma only, not official tax invoices; independent app, not affiliated with any government agency | `InvoiceAppMVP_v1/store/listing/en-ca.md` |

### Billing & Simple Invoice Maker assets
| Asset | Destination | Source |
| --- | --- | --- |
| 512 icon | `public/apps/simple-invoice-maker/icon.png` | `InvoiceAppMVP_v1/store/assets/icon-512.png` |
| Screenshot Invoice list | `public/apps/simple-invoice-maker/screens/01-invoice-list.jpg` | `InvoiceAppMVP_v1/store/assets/screenshots/en-ca/03-invoice-list.png` (optimized 540×960 JPEG, quality 82) |
| Screenshot Create | `public/apps/simple-invoice-maker/screens/02-create-invoice.jpg` | `InvoiceAppMVP_v1/store/assets/screenshots/en-ca/04-create-invoice.png` (optimized 540×960 JPEG, quality 82) |
| Screenshot Preview | `public/apps/simple-invoice-maker/screens/03-invoice-preview.jpg` | `InvoiceAppMVP_v1/store/assets/screenshots/en-ca/05-invoice-preview.png` (optimized 540×960 JPEG, quality 82) |
| Screenshot Ready | `public/apps/simple-invoice-maker/screens/04-invoice-ready.jpg` | `InvoiceAppMVP_v1/store/assets/screenshots/en-ca/06-invoice-ready.png` (optimized 540×960 JPEG, quality 82) |

## 2c. MileSaver

| Claim | Value | Source |
| --- | --- | --- |
| Display name | MileSaver (Google Play title: `MileSaver: Mileage Tracker App`; renamed from AutoMile, package unchanged) | Approved rebrand plan (REQ-47, 2026-12-18); MileSaver rename (2026-12-21) |
| Package | `com.dashze.mileagetracker` | Approved rebrand plan (REQ-47, 2026-12-18); MileSaver rename (2026-12-21) |
| Version documented | 1.0.1 | MileSaver rename (2026-12-21) |
| Categories / tabs | Drives, Reports, Settings; 3 tabs | `MillageTrackerApp/app/(tabs)/`; `AGENTS.md` |
| Feature scope | Manual drive logging only: title + distance in km converted to miles (`km ÷ 1.609344`); Business/Personal classification with a required written purpose for Business; optional tags; editable active vehicle; Current Year / Last Year / Custom date ranges; PDF Audit Log + CSV exports; 2026 IRS business mileage rate; local offline-first storage. Map route is locked/disabled (“Soon”); no GPS tracking, automatic drive detection, fuel calculator, or expense ledger | Approved rebrand plan (REQ-47); `MillageTrackerApp/AGENTS.md`; `store-assets/listing.md`; `store-assets/screenshots/README.md` |
| Free plan | 11 drive creations per local calendar month, device-local counter, reset each local month, deleting a drive does not refund a slot | `MillageTrackerApp/AGENTS.md`; `lib/quota.ts` |
| Pro subscription | MileSaver Pro: $11.00/month or $117.99/year (about $9.83/month; “Save 11%” badge); auto-renewing Google Play Billing; optional 3-day free trial only if offered at Google Play checkout | Approved rebrand plan (REQ-47); `MillageTrackerApp/AGENTS.md`; `store-assets/listing.md`; `app/paywall.tsx` |
| Local storage | Drives, vehicles, settings, device-local monthly usage counter, local subscription snapshot (product ID, active flag, expiry, source, last checked); no account, no developer backend. Location-based address/coordinate fields and geocode cache are reserved for future map features and are not populated by logging in 1.0.1 | Approved rebrand plan (REQ-47); `store-assets/legal/privacy-policy.html`; `types/trip.ts`; `store/` |
| Location | Optional foreground-only location permission may be requested at onboarding; 1.0.1 does not read or use location to log drives, Map route is locked/disabled, logging is manual by title + distance; no background location, activity recognition, or boot permissions; no GPS tracking or auto-detection | Approved rebrand plan (REQ-47); `MillageTrackerApp/app.json`; `store-assets/legal/privacy-policy.html`; `docs/MVP_SPEC.md` |
| Telemetry | Native builds: Firebase Analytics + Crashlytics (`@react-native-firebase`) — events `app_opened`, `drive_created`, `quota_limit_reached`, `paywall_viewed`, `drive_classified`; no addresses, business-purpose text, tags, or trip content; may process Android advertising ID where available; web builds use no-op telemetry adapter | `MillageTrackerApp/lib/telemetry.native.ts`; `store-assets/legal/privacy-policy.html`; `store-assets/data-safety.md` |
| Payments | Google Play Billing processes MileSaver Pro subscriptions; app receives entitlement/product status only, never card details | `MillageTrackerApp/app/paywall.tsx`; `store-assets/legal/privacy-policy.html` |
| Exports | Range-scoped PDF Audit Log and CSV generated on device and shared through OS share sheet; JSON deferred | `MillageTrackerApp/AGENTS.md`; `store-assets/legal/privacy-policy.html` |
| Ads / sale | No ads, no ad networks or data brokers, no sale of personal data | `MillageTrackerApp/AGENTS.md`; `store-assets/legal/privacy-policy.html` |
| Tax disclaimer | Recordkeeping/calculation tool; not tax, legal, or accounting advice; not affiliated with the IRS or Google; 2026 IRS business rate $0.76/mile is a US reference | `MillageTrackerApp/store-assets/legal/terms-of-service.html`; `constants/theme.ts` (`IRSRates`) |
| Target audience | Adults 18+; not directed to children under 13 | `MillageTrackerApp/store-assets/legal/privacy-policy.html`; Play Console App content |
| Policy effective date | 21 December 2026 | `src/pages/privacy/milesaver.astro`; `src/pages/terms/milesaver.astro` |
| Standalone policy URL | `https://dashze.com/privacy/milesaver/` | This site |
| Standalone terms URL | `https://dashze.com/terms/milesaver/` | This site |
| Legacy URLs | `/privacy/milelog-ai/` and `/terms/milelog-ai/` redirect (meta refresh + canonical) to `/privacy/milesaver/` and `/terms/milesaver/`; `/apps/automile/`, `/privacy/automile/`, and `/terms/automile/` redirect (meta refresh + canonical) to `/apps/milesaver/`, `/privacy/milesaver/`, and `/terms/milesaver/` | `src/pages/privacy/milelog-ai.astro`; `src/pages/terms/milelog-ai.astro`; `src/pages/apps/automile.astro`; `src/pages/privacy/automile.astro`; `src/pages/terms/automile.astro` |
| Data deletion steps | `https://dashze.com/support/#data-deletion` | This site |
| Policy source | Rebranded from the MileLog AI policy/terms and renamed AutoMile → MileSaver into `src/pages/privacy/milesaver.astro` and `src/pages/terms/milesaver.astro`; version 1.0.1, package `com.dashze.mileagetracker`, effective 21 December 2026 | This site; approved rebrand plan (REQ-47); MileSaver rename (2026-12-21) |
| Contact email | support@dashze.com (studio mailbox; responses within 2 business days) | Studio policy; `MillageTrackerApp/store-assets/legal/` |

### MileSaver assets
| Asset | Destination | Source |
| --- | --- | --- |
| 512 icon | `public/apps/milesaver/icon.png` | `MillageTrackerApp/store-assets/graphics/icon-512.png` |
| Screenshot Drives | `public/apps/milesaver/screens/01-drives.jpg` | `MillageTrackerApp/store-assets/screenshots/01-drives.png` (optimized 540×960 JPEG, quality 82) |
| Screenshot Reports | `public/apps/milesaver/screens/03-reports.jpg` | `MillageTrackerApp/store-assets/screenshots/03-reports.png` (optimized 540×960 JPEG, quality 82) |

> All four phone screenshots in `MillageTrackerApp/store-assets/screenshots/`
> (`01-drives.png`–`04-settings.png`, 1080×1920) were recaptured on 2026-12-21 from the signed
> **MileSaver 1.0.1 (versionCode 3)** build installed on emulator `Medium_Phone_API_36.1`
> (package `com.dashze.mileagetracker`, label `MileSaver`; `04-settings.png` shows
> `MILESAVER PRO`, `02-add-drive.png` shows Manual selected + locked Map route `SOON`). The website
> publishes only the optimized 540×960 JPEG copies of `01-drives.png` and `03-reports.png`; the
> full set is in the Play listing as `Change Phone screenshots` (saved, not yet submitted).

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
| “No ad SDKs” | Posture Plus, Billing & Simple Invoice Maker, and MileSaver bundle no ads or ad SDK | True for current apps; keep it true or update the line |
| “No account walls” | Posture Plus, Billing & Simple Invoice Maker, and MileSaver have no accounts | True |
| “Local-first by default” | App content stays on device in all three apps | True with documented exceptions: Posture Plus optional YouTube playback and Billing & Simple Invoice Maker + MileSaver Firebase telemetry |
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
