# Google Play Data-Safety Matrix

> Copy-paste source for Play Console → **App content → Data safety**.
> Keep this file in sync with the published policy and the actual app build.
> Last reviewed: 2026-12-21.

## How to read this

Google Play defines **collection** as data transmitted off the device. Data that only lives in
app-private storage is not “collected” for the Data safety form, but it still belongs in the
privacy policy. **Shared** means transferred to a third party for the developer's own purposes;
a service provider processing data on the developer's behalf is normally declared as “not shared”
(Google's form explains the service-provider exception).

---

## 1. Posture Plus — `com.dashze.postureplan`

### Summary
- No account, no sign-up, no ads, no in-app purchases, no developer backend.
- Progress, settings, and routine selections stay in app-private storage.
- No analytics SDK and no crash-reporting SDK.
- The only off-device path is the optional **YouTube embedded player** used for exercise videos.
- Dashze Labs does not receive or store any user data.

### Data types
| Play category | Data type | Collected | Shared | Optional / control | Purpose | Policy section |
| --- | --- | --- | --- | --- | --- | --- |
| — (none by Dashze Labs) | — | **No** | No | — | — | §3, §5 |
| Device or other IDs | Device or other IDs (via YouTube playback) | **Yes, only if a video is played** | **Yes — Google/YouTube** | Optional: written step guide works without video | App functionality (video playback) | §4 |
| App activity | In-app actions / video playback (via YouTube) | **Yes, only if a video is played** | **Yes — Google/YouTube** | Optional: video can be skipped | App functionality (video playback) | §4 |

### On-device only (not “collected”)
| Data | Where | Why |
| --- | --- | --- |
| Selected routine, saved routines | Sembast app-private DB | Personalisation |
| Completion records, streak, total minutes, history | Sembast app-private DB | Progress |
| Settings (sound, etc.) | Shared preferences / DB | Remember choices |
| Content catalog | Bundled asset + seeded DB | Offline content |

### Handling answers
| Question | Answer |
| --- | --- |
| Is any collected data encrypted in transit? | **Yes** — YouTube playback uses HTTPS. |
| Can users request data deletion? | **Yes** — clear app data/uninstall removes local data; email `support@dashze.com` for questions. Dashze Labs holds no server-side records. |
| Is data collected for advertising or marketing? | **No.** |
| Is data sold? | **No.** |
| Do you share data with third parties? | Only the optional YouTube player, which sends playback/device data to Google under Google's policy. Dashze Labs does not receive it. |
| Is all data collection optional? | **Yes** — video is optional; the written guide is always available. |
| Third-party advertising SDK? | **No.** |
| Directed at children? | **No** — general audience. |
| Health data? | **No health data is collected or transmitted.** Routine completion stays on-device. |

### Decision required before submission
**Option A (recommended, no app change):** declare “Device or other IDs” and “App activity”
as collected/shared with Google for video playback, optional. This is the conservative answer.

**Option B (app change):** remove YouTube embeds and ship only the authored step guide/photos,
then the app can answer “No data collected” with no third-party exception. This requires a
Posture Plus code change and a new build — out of scope for the website.

> Do not answer “No data collected” while the YouTube player is present. The app sends requests
> to YouTube when a user plays a video.

---

## 2. MileSaver — `com.dashze.mileagetracker`

Policy: `https://dashze.com/privacy/milesaver/` · Terms: `https://dashze.com/terms/milesaver/` ·
Deletion steps: `https://dashze.com/support/#data-deletion` · Version documented: 1.0.1.

### Summary
- No account, no sign-in, no ads, no developer backend.
- Drives, vehicles, settings, device-local monthly usage counter, and the local subscription snapshot stay in app-private storage. Address/coordinate fields and the geocode cache are reserved for future map features and are not populated by logging in 1.0.1.
- Optional foreground location permission may be requested at onboarding; the 1.0.1 release does not read or use location to log drives (Map route is locked/disabled; Manual logging is title + distance) and has no background location, activity recognition, or boot permissions. This release does not include GPS tracking, automatic drive detection, a fuel calculator, or an expense ledger.
- Google Firebase Analytics and Firebase Crashlytics collect limited usage events, device/app information, identifiers, and crash diagnostics in native builds; web builds use a no-op telemetry adapter.
- Google Play Billing processes MileSaver Pro subscriptions ($11.00/month or $117.99/year, optional 3-day trial only if offered at checkout); the app receives entitlement/product status only, never card details.
- No data sale, no cross-context behavioral advertising.

### Data types (Play Console declaration as submitted)
| Play category | Data type | Collected | Shared | Optional? | Purposes | Policy section |
| --- | --- | --- | --- | --- | --- | --- |
| Financial info | Purchase history (subscription product/entitlement status via Google Play) | **Yes** | No | No (required for Pro purchases) | App functionality | §6 |
| App info and performance | Crash logs (Crashlytics) | **Yes** | No | No | App functionality, Analytics | §5 |
| App info and performance | Diagnostics (Firebase telemetry, non-fatal errors) | **Yes** | No | No | App functionality, Analytics | §5 |
| Device or other IDs | Device/installation identifiers; Android advertising ID where available (Firebase) | **Yes** | No | No | App functionality, Analytics | §5 |
| App activity | App interactions (five custom events listed below) | **Yes** | No | No | App functionality, Analytics | §5 |

Custom events: `app_opened`; `drive_created` (`entry_mode`, `category`); `quota_limit_reached`; `paywall_viewed` (`source`); `drive_classified` (`category`). No address text, business-purpose text, tags, vehicle details, or trip content.

### Location / permissions
- Foreground location permission is requested optionally at onboarding (planned map feature). In 1.0.1 it is not used to log drives: Map route is locked/disabled, Manual mode needs no location, and denying permission leaves all current features working. GPS tracking, automatic drive detection, a fuel calculator, and an expense ledger are not included in this release.
- Release manifest: foreground-only location; no `ACCESS_BACKGROUND_LOCATION`, `FOREGROUND_SERVICE`, `ACTIVITY_RECOGNITION`, or boot permissions.
- Location is declared **not collected** (Play Console form: no Approximate/Precise location data types). Firebase Analytics may derive coarse region from IP; revisit if Play guidance changes or map features ship.

### On-device only (not “collected”)
| Data | Where | Why |
| --- | --- | --- |
| Drive records: timestamps, manual title, miles, deduction, classification, business purpose, tags, vehicle ID, odometer values, rate, entry mode (address/coordinate fields reserved for future map features, not populated in 1.0.1) | MMKV on native, localStorage on web | Recordkeeping, reports, exports |
| Vehicle details: make, model, year, nickname, odometer, connection choice | MMKV/localStorage | Vehicle defaults and odometer fields |
| Settings and preferences | MMKV/localStorage | Remember choices |
| Subscription snapshot: product ID, active flag, expiry, source, last checked | MMKV/localStorage | Unlock Pro and support Restore Purchases |
| Device-local monthly usage counter (month key + drive count) | MMKV/localStorage | Free plan: 11 drive creations per local calendar month |
| Geocoding cache keyed by rounded coordinates (reserved; not used in 1.0.1) | MMKV/localStorage | Avoid duplicate lookups (future map features) |

### Handling answers (App content declarations)
| Question | Answer |
| --- | --- |
| Does the app collect or share required data types? | **Yes** (collected; not shared) |
| Is all collected data encrypted in transit? | **Yes** — Firebase and Google Play use HTTPS/TLS. |
| Do you provide a way for users to request data deletion? | **Yes** — clear storage/uninstall removes local data; email `support@dashze.com` for telemetry deletion requests (target response 2 business days; confirmation within 30 days per global policy). URL: `https://dashze.com/privacy/milesaver/#retention` (or `https://dashze.com/support/#data-deletion`). |
| Is data collection required or can users choose? | **Required** for the telemetry types above in native builds; no in-app telemetry opt-out in 1.0.1. Location permission is optional and unused for logging. |
| Is data sold? | **No.** |
| Ads? | **No ads.** Ads declaration = “No, my app does not contain ads”. |
| Advertising ID declaration? | **Yes — Analytics** (Firebase merges `com.google.android.gms.permission.AD_ID`; not used for advertising by us). |
| Account creation? | **No** — Sign in details = No restricted access. |
| Target audience? | **18 and over**; not directed to children under 13. |
| Financial features? | **None** — in-app subscription is handled by Google Play Billing. |
| Health apps? | **No.** |
| Government apps? | **No.** |

### Consistency checklist for MileSaver
- [ ] Keep `com.dashze.mileagetracker`, version 1.0.1, policy/terms pages, and this matrix aligned if the package or build changes.
- [ ] If advertising ID collection is disabled in Firebase, update the Data safety declaration, Ads ID declaration, and policy §5 together.
- [ ] Do not mark Location as collected while 1.0.1 keeps the Map route locked; revisit when map/geocoding features ship.
- [ ] Update policy if an in-app telemetry opt-out is added.
- [ ] Legacy `/privacy/milelog-ai/`, `/terms/milelog-ai/`, `/privacy/automile/`, `/terms/automile/`, and `/apps/automile/` routes remain redirect-only to the canonical MileSaver URLs; keep the new URLs in Play Console.

---

## 3. Future Dashze Labs apps

No other app is shipped. When one ships, add a row set here and a policy section before the
Play listing goes live. Default stance for new Dashze Labs apps:

- No accounts unless the product genuinely requires one.
- No ad SDKs.
- No analytics without an explicit product decision and a policy update.
- Local-first storage; any sync/backend documented separately.
- If a third-party SDK or embed is added, declare it here and in the policy before release.

---

## 4. Consistency checklist

- [ ] Every data type on the Play listing appears in the matching policy.
- [ ] Every data type in the policy appears in this matrix.
- [ ] The “optional” control in the matrix matches the in-app behaviour.
- [ ] The deletion path in the matrix matches the policy and the support page.
- [ ] The service-provider wording matches Play's definition.
- [ ] Posture Plus's YouTube disclosure is present in the policy and the matrix.
- [ ] No “no data collected” claim survives next to a third-party player or SDK.
- [ ] The Play Console developer name is **Dashze Labs** and matches the site and policy.
