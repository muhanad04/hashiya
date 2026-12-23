# What browsers can do now

Checked on 23 December 2026 against the web-features data behind Baseline. Models often reach for a library, or avoid a feature, because their knowledge is older than the browser. "Everywhere" means the current Chrome, Edge, Firefox and Safari. "Widely available" means it has been so for 30 months.

### New, and in all major browsers

Use them with a fallback if you support older versions. Short working code for the ones agents avoid is in [recipes](recipes.md).

| Feature | Since | Replaces |
|---|---|---|
| CSS anchor positioning | Dec 2026 | Most uses of Floating UI |
| `Temporal` | Dec 2026 | Date libraries, for calculation and time zones |
| `<dialog closedby>` | Dec 2026 | Click-outside code |
| `popover="hint"` | Dec 2026 | Tooltip stacking code |
| View transitions between pages | Dec 2026 | Single-page apps built only for transitions |
| `using` for cleaning up | Dec 2026 | `try` and `finally` around handles |
| Scroll-driven animations | Oct 2026 | Scroll listeners for progress and reveal effects |
| `overflow-anchor` | Sep 2026 | Scroll correction when content is added above |
| `text-box` trimming | Aug 2026 | Magic padding to centre text |
| `sibling-index()` | Aug 2026 | `--i` written by hand for stagger |
| `Intl.Locale` week info | Jul 2026 | Tables of weekends and first days |
| `field-sizing: content` | Jun 2026 | Auto-growing textarea scripts |
| `contrast-color()` | Apr 2026 | Computing black or white text in script |
| `@scope` | Mar 2026 | Some class-name isolation |
| `command` and `commandfor` | Dec 2025 | Small open and close handlers |
| View transitions in one page | Oct 2025 | FLIP code |
| `content-visibility` | Sep 2025 | Some list virtualisation |
| `popover` | Jan 2025 | Portals, z-index, outside-click code |
| `scrollbar-gutter` | Dec 2024 | Scrollbar compensation |
| `@starting-style`, `allow-discrete` | Aug 2024 | Mount and unmount animation wrappers |

### Widely available

`<dialog>`, `inert`, container queries, `:has()`, CSS nesting, cascade layers, `subgrid`, `light-dark()`, `oklch()`, `text-wrap: balance`, `:focus-visible`, `:user-invalid`, `:dir()`, logical properties, `dvh`, `linear()` easing, `structuredClone`, `AbortSignal.any`, `Intl.Segmenter`, `Promise.withResolvers`, Set methods, `BroadcastChannel`, Web Locks, WebAuthn.

### Not everywhere yet

| Feature | Missing in | Until then |
|---|---|---|
| Customizable `<select>` | Firefox | Native select |
| `interpolate-size` | Firefox, Safari | Grid rows from `0fr` to `1fr` |
| `text-wrap: pretty` | Firefox | Nothing, it degrades |
| `scheduler.yield()` | Safari | `setTimeout(0)` |
| `hidden="until-found"` | Safari | Stays hidden |
| `overscroll-behavior`, full | Safari | Test nested scrolling |
| `if()` in CSS | Firefox | Classes or custom properties |

### Check instead of remembering

> **Must** when a feature decides the design. Look it up on [web-platform-dx](https://web-platform-dx.github.io/web-features-explorer/) or run `npx --yes -p web-features node -e "import('web-features').then(m=>console.log(m.features['anchor-positioning'].status))"`. Use `@supports` for CSS and feature tests for script. Never detect browser names.
