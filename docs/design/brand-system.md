# Dashze Brand & Design System

> Source of truth for the visual language. Implemented in `src/styles/tokens.css`,
> `src/styles/base.css`, and `src/styles/components.css`.

## 1. Positioning

**Dashze** is an independent mobile app studio in İstanbul building focused apps for
**work, play, and wellbeing**. The through-line is not a single product category — it is a
way of building:

- **Local-first.** Progress and settings stay on the device unless an app explicitly needs a service.
- **One job done well.** Small surfaces, clear rules, no feature bloat.
- **Calm by default.** No ads, no account walls, no dark patterns.
- **Honest privacy.** Plain-English policies, visible switches, no tracking for tracking's sake.

**Tagline options**
- Primary: *Small apps. Serious craft.*
- Supporting: *Apps for work, play, and wellbeing.*
- Privacy line: *Local-first by default.*

**Voice:** plainspoken, confident, warm. Short sentences. Concrete verbs. Never “revolutionary”,
“game-changing”, “seamless”, or “empowering”. No exclamation marks in body copy.

## 2. Logo

### Mark
A 36×36 rounded square (`radius 11`) filled with the violet gradient, containing three
white rounded dashes stacked diagonally at −18°. The dashes read as both a “d” abstracted
and a “dash” — a small, memorable studio mark.

- Container: `viewBox="0 0 36 36"`, background `#4B3AF0` → `#7C5CFF` diagonal gradient.
- Dashes: `#FFFFFF`, heights 4, widths 15/11/7, radius 2, offsets staggered.
- Clear space: half the mark height on all sides.
- Minimum size: 20 px (favicon), 28 px in nav.

### Wordmark
Lowercase `dashze` in the sans stack, weight 750, letter-spacing `-0.055em`, ink `#0B0F1A`.
The mark sits to the left with a 10 px gap. On dark surfaces the wordmark is `#FFFFFF`.

### Don'ts
- Do not stretch, outline, or add a drop shadow to the wordmark.
- Do not place the mark on a same-color violet background.
- Do not use the category colors for the brand mark.

## 3. Palette

### Core
| Token | Hex | Use |
| --- | --- | --- |
| `--ink` | `#0B0F1A` | Headings, primary text |
| `--ink-2` | `#141A2A` | Footer background, dark cards |
| `--ink-3` | `#1F2740` | Dark hover, borders on dark |
| `--paper` | `#FBFBF8` | Page background |
| `--paper-2` | `#F4F4EF` | Alternating section band |
| `--line` | `#E4E4DC` | Borders, dividers |
| `--line-strong` | `#CFCFC4` | Hover borders |
| `--muted` | `#5B6270` | Body secondary text |
| `--muted-2` | `#7A8190` | Micro-labels, captions |

### Brand
| Token | Hex | Use |
| --- | --- | --- |
| `--accent` | `#4B3AF0` | Primary CTAs, links, kicker |
| `--accent-hover` | `#3A2AD8` | CTA hover |
| `--accent-soft` | `#EDEAFF` | Eyebrow pill, selected states |
| `--accent-ink` | `#2E1FB8` | Accessible accent text on soft |
| `--mint` | `#0E9F6E` | Success, fitness accent |
| `--mint-soft` | `#E5F8F0` | Fitness tint |
| `--orange` | `#F05A24` | Games accent |
| `--orange-soft` | `#FFF0E9` | Games tint |
| `--blue` | `#2563EB` | Business accent |
| `--blue-soft` | `#E8EFFF` | Business tint |
| `--amber` | `#B45309` | Warning text / concept badge |

### Contrast notes
- Body text `--muted` on `--paper` = 6.1:1 (AA).
- `--accent` on white = 7.7:1 (AAA for normal text).
- `--mint` on white = 3.3:1 — use for large text/icons only; use `#0B7A57` for small text.
- `--orange` on white = 3.6:1 — use for badges/icons; pair with `--orange-soft` for text.
- Never place white body text on `--mint` or `--orange` without checking 4.5:1.

## 4. Typography

### Families
- **Sans:** `-apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, Helvetica, Arial, sans-serif`
- **Mono:** `ui-monospace, "SF Mono", SFMono-Regular, Menlo, Consolas, monospace`

No web fonts are downloaded. This keeps the site fast and third-party-free.

### Scale
| Role | Size | Weight | Tracking | Line height |
| --- | --- | --- | --- | --- |
| Display / H1 | `clamp(40px, 5.4vw, 68px)` | 750 | `-0.045em` | 1.05 |
| H2 | `clamp(28px, 3.4vw, 44px)` | 720 | `-0.035em` | 1.12 |
| H3 | `clamp(20px, 2vw, 26px)` | 680 | `-0.025em` | 1.25 |
| H4 | `18px` | 650 | `-0.015em` | 1.35 |
| Lede | `18–20px` | 450 | `-0.01em` | 1.6 |
| Body | `16px` | 400 | `0` | 1.65 |
| Small | `14px` | 450 | `0` | 1.55 |
| Micro / mono | `12px` | 600 | `0.08em` uppercase | 1.4 |

### Rules
- One `h1` per page.
- Headings use `--ink`; ledes use `--muted`.
- Max line length: 68 characters for body, 18 words for H1.
- Use `<em>` only for the highlighted phrase in a hero H1 (background highlight, not italic).

## 5. Spacing & Layout

- Base unit: 4 px.
- Container: `max-width: 1200px`, padding `0 24px` (16 px below 420 px).
- Section padding: `96px 0` desktop, `64px 0` mobile.
- Grid gap: 24 px (cards), 48 px (two-column hero).
- Card radius: 18 px. Pill radius: 999 px. Button radius: 11 px.
- Borders: 1 px `--line`; hover `--line-strong`.
- Shadow: `0 1px 2px rgba(11,15,26,.05), 0 12px 32px -16px rgba(11,15,26,.16)`.

Breakpoints: `1100px`, `900px`, `680px`, `420px`.

## 6. Components

### Buttons
- **Primary:** accent background, white text, 44 px min height, 11 px radius, 1 px lift on hover.
- **Ghost:** paper background, ink text, 1px line border.
- **Dark:** ink background, white text (footer/CTA band).
- **Disabled:** 45% opacity, `cursor: not-allowed`, no hover lift, `aria-disabled="true"`.
- Sizes: `sm` 36 px, default 44 px, `lg` 52 px.
- Focus: 3 px `rgba(75,58,240,.28)` ring + 2 px offset.

### Pills / badges
- Category badge: soft tint background, 11 px uppercase mono, 6 px dot in the category color.
- Status badge: neutral `--paper-2` for “Coming soon”, mint for “Live”, amber for “Concept”.
- Feature chip: white background, 1 px line, 13 px text, 999 px radius.

### Cards
- App card: 18 px radius, 1 px line, white, 24 px padding, icon 56 px, hover lift 2 px + border darken.
- Featured card: 2-column at ≥ 900 px, tinted gradient background derived from the app accent.
- Category card: top 3 px accent bar, icon tile, title, one-line, count/label.
- Principle card: no border, left 2 px accent rule, mono number.

### Section head
- Kicker: 12 px mono, uppercase, accent, 0.11em tracking.
- H2 + one-sentence lede, max 640 px.
- Optional right-aligned link (“View all apps →”).

### Header
- Sticky, 68 px, paper at 86% opacity + 14 px blur, 1 px bottom line.
- Left: mark + wordmark. Center: Apps, Studio, Privacy, Support. Right: “See our apps” primary sm.
- Mobile: wordmark + `<details>` menu; no JS.

### Footer
- `--ink-2` background, 4 columns: Apps, Studio, Legal, Contact.
- Bottom line: © 2026 Dashze Labs · İstanbul, Türkiye · “No cookies, no trackers.”
- Links use `#AAB2C8`, hover white.

### Legal prose
- Max width 760 px, body 16.5 px, `h2` 24 px with 40 px top margin, `h3` 18 px.
- Summary callout: `--accent-soft` background, 1 px `#DCD7FF`, 14 px radius.
- Tables: full width, 1 px lines, `overflow-x: auto` wrapper on mobile.
- TOC: sticky at ≥ 1024 px, 13 px links, active state accent.

## 7. Motion

- Standard transition: `160ms ease`.
- Hover lift: `translateY(-2px)` on cards/buttons only.
- No parallax, no scroll-jacking, no autoplay video.
- `@media (prefers-reduced-motion: reduce)` removes transforms and smooth scrolling.

## 8. Iconography

- Inline SVG, 24×24 viewBox, `stroke-width: 1.6`, round caps/joins.
- Icons are line-only in `--ink` or `--accent`; category icons may use the category color.
- No emoji in UI copy (except inside actual app screenshots).

## 9. Imagery

- App detail screenshots are real, uncomposited captures from the app repos. The home hero uses illustrated category mockups (business/games/wellbeing) generated from `tool/hero_illustrated.html`; they are not claims about shipping apps.
- Hero screens are captured at 2x and served as WebP 1x/2x with a JPEG fallback, `decoding="sync"`, and `fetchpriority="high"`. The frame has no notch line, uses concentric radii (30/21 px), and a paper-coloured screen placeholder so lazy images never flash black.
- Google Play screenshots should be a separate 1080×1920 export with large marketing copy and safe margins; do not reuse the small hero UI mockups as store screenshots.
- Device frames are CSS-only (rounded 28 px, 8 px ink border, subtle shadow).
- Screenshot corners are clipped by the device frame; never stretch aspect ratio.
- Decorative gradients use two low-opacity radial blobs (violet + mint), never a full rainbow.

## 10. Copy Patterns

- **Hero:** promise + proof of craft, not a feature list.
- **App card:** one sentence on what it does, one sentence on why it is different.
- **Privacy:** state the behaviour, then the control, then the exception.
- **CTA:** verb-first (“Explore apps”, “Read the policy”, “Email us”).
- **Status:** “Live on Google Play”, “Coming soon to Google Play”, “Concept”.
- **Numbers:** only verified counts (33 exercises, 8 programs, 9 routines).
