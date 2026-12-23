# Layout and stability

Where things sit, how they adapt, and why nothing should jump.

### Nothing moves unless the person moved it

Common causes, and the fix for each:

| Cause | Fix |
|---|---|
| Image or video without a size | `width` and `height` attributes, `height: auto` in CSS |
| Label turns bold when selected | Invisible bold copy in the same grid cell |
| Button text changes while busy | Both labels in one grid cell |
| Border added on hover or focus | Transparent border from the start, or `outline` |
| Scrollbar appears | `scrollbar-gutter: stable` |
| Skeleton is not the size of the result | Build it from the same component |
| Web font arrives | A fallback adjusted with `size-adjust` |
| Changing digits | `font-variant-numeric: tabular-nums` |

> **Must.** Cumulative layout shift of 0.1 or less at the 75th percentile: [web.dev: Vitals](https://web.dev/articles/vitals), [Optimize CLS](https://web.dev/articles/optimize-cls)
> **Check:** record the load and the main interaction in DevTools with layout shift regions on.

### Let content and space decide, then add breakpoints

Start with normal flow, `flex-wrap`, `grid` with `minmax()`, and `clamp()`. Add a breakpoint where the content breaks, not where a device is. Give a component a container query when it lives in both wide and narrow places.

> **Should.** Container queries are widely available. Patterns: [Every Layout](https://every-layout.dev/)
> **Check:** drag the window slowly from 1920 to 320 px. There is no width at which it looks broken.

### It works at 320 px and at 400% zoom

No sideways scrolling of the page. Tables, maps, code and diagrams may scroll inside their own box.

> **Must.** [WCAG 1.4.10](https://www.w3.org/TR/WCAG22/#reflow)
> **Check:** `document.documentElement.scrollWidth` equals `clientWidth` at 320.

### Children may shrink

Grid and flex children refuse to become narrower than their content. That one default causes most overflow. Set `min-inline-size: 0` on children that hold text, use `minmax(0, 1fr)` for tracks, and `overflow-wrap: anywhere` for names and links.

> **Must.**
> **Check:** put a 60-character word without spaces in every text slot.

### Design with bad content

Try no text, one letter, 300 letters, a missing image, zero, minus, a million, one item, none, five hundred, and Arabic. Decide for each text whether it wraps, clamps or is cut with a way to see the rest.

> **Must.**

### Use logical properties

`margin-inline-start`, `padding-block`, `inset-inline-end`, `text-align: start`. The layout then mirrors for Arabic without a second stylesheet.

> **Should.** Widely available. See [Arabic and right-to-left](arabic.md)

### Space comes from a scale

Pick about eight steps, for example 4, 8, 12, 16, 24, 32, 48, 64, and use nothing else. Space inside a group is smaller than space between groups. This does more for clarity than boxes and lines.

> **Should.** The values are a common start, not a law.
> **Check:** list the spacing values in the CSS. Anything used once is a mistake or needs a reason.

### Nested scrolling is contained

`overscroll-behavior: contain` on scrolling panels, menus and dialogs, so that reaching the end does not scroll the page behind. Avoid more than one vertical scroller on a phone.

> **Should.** Safari still lacks full support, so test there.

### Respect the edges of the device

Use `dvh` or `svh` rather than `vh` for full-height panels, and `env(safe-area-inset-*)` for fixed bars.

> **Should.**

### Density follows the job

Repeated daily work wants more on screen and smaller gaps. Occasional or stressful tasks want one thing at a time. Change the space, not the text size, and keep targets at least 24 px.

> **Should.**
