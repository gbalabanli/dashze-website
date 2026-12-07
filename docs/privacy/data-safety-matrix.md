# Google Play Data-Safety Matrix

> Copy-paste source for Play Console → **App content → Data safety**.
> Keep this file in sync with the published policy and the actual app build.
> Last reviewed: 2026-12-07.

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

## 2. Future Dashze Labs apps

No other app is shipped. When one ships, add a row set here and a policy section before the
Play listing goes live. Default stance for new Dashze Labs apps:

- No accounts unless the product genuinely requires one.
- No ad SDKs.
- No analytics without an explicit product decision and a policy update.
- Local-first storage; any sync/backend documented separately.
- If a third-party SDK or embed is added, declare it here and in the policy before release.

---

## 3. Consistency checklist

- [ ] Every data type on the Play listing appears in the matching policy.
- [ ] Every data type in the policy appears in this matrix.
- [ ] The “optional” control in the matrix matches the in-app behaviour.
- [ ] The deletion path in the matrix matches the policy and the support page.
- [ ] The service-provider wording matches Play's definition.
- [ ] Posture Plus's YouTube disclosure is present in the policy and the matrix.
- [ ] No “no data collected” claim survives next to a third-party player or SDK.
- [ ] The Play Console developer name is **Dashze Labs** and matches the site and policy.
