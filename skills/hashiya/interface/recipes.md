# Working code for new browser features

Models know that these exist and still write the older, longer version. Copy the short one. Support dates are in [platform](platform.md).

### Open and close a dialog without script

```html
<button commandfor="cancel" command="show-modal">Cancel booking</button>
<dialog id="cancel" closedby="any" aria-labelledby="cancel-title">
  <form method="dialog">
    <h2 id="cancel-title">Cancel this booking?</h2>
    <button value="keep" autofocus>Keep booking</button>
    <button value="cancel">Cancel booking</button>
  </form>
</dialog>
```

`method="dialog"` closes it and puts the pressed value in `dialog.returnValue`, read in the `close` event. Reset `returnValue` to `''` before opening again, or Escape reports the last answer.

> **Should.** `command` since December 2025, `closedby` since December 2026.

### Animate something in and out of the page

One rule for the closed state, one for open, one for where it starts. It works for `dialog`, `popover` and anything that switches `display`.

```css
.card { opacity: 0; translate: 0 8px;
  transition: opacity .15s, translate .15s, display .15s allow-discrete, overlay .15s allow-discrete }
.card:popover-open { opacity: 1; translate: 0 0; transition-duration: .2s }
@starting-style { .card:popover-open { opacity: 0; translate: 0 8px } }
```

Put `@starting-style` after the open rule, since both have the same strength. `overlay` keeps the element above the page while it leaves. Firefox and Safari ignore it, so the last frames may be drawn beneath a sticky header.

> **Should.** [MDN: @starting-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@starting-style)

### Place a popover beside its button

```css
.menu { position-area: block-end span-inline-end; position-try-fallbacks: flip-block, flip-inline; margin: 4px 0 }
```

A popover opened with `popovertarget` is already tied to its button, so no `anchor-name` is needed. Set `margin` yourself, because the browser's own style centres it.

> **Should.** [MDN: position-area](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-area)

### Move a list smoothly when it is sorted or filtered

```js
function change(update) {
  if (!document.startViewTransition || matchMedia('(prefers-reduced-motion: reduce)').matches) return update()
  document.startViewTransition(update)
}
```

```css
.row { view-transition-name: match-element; view-transition-class: row }
::view-transition-group(.row) { animation-duration: .25s }
```

The page takes no presses while it runs, so keep it under 300 ms and never use it for something done many times a minute. Only name what is on screen: 200 names are slow. For movement that can be interrupted, measure and use `element.animate()`.

> **Should.** [MDN: View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)

### Accordion that opens smoothly

```css
details::details-content { display: grid; grid-template-rows: 0fr; overflow: clip;
  transition: grid-template-rows .2s, content-visibility .2s allow-discrete }
details[open]::details-content { grid-template-rows: 1fr }
details > div { min-block-size: 0 }
```

It stays a real `<details>`, so the browser's own search finds and opens closed answers. A `<div>` with `visibility: hidden` loses that.

> **Should.** `::details-content` since September 2025.

### Dates that survive zones and clock changes

```js
const zone = 'Asia/Muscat'
const now = Temporal.Now.zonedDateTimeISO(zone)
let next = now.toPlainDate().add({ days: (4 - now.dayOfWeek + 7) % 7 })      // 4 is Thursday
  .toZonedDateTime({ timeZone: zone, plainTime: '19:00' })
if (Temporal.ZonedDateTime.compare(next, now) <= 0) next = next.add({ weeks: 1 })
next.withTimeZone('Europe/London').toLocaleString('en-GB', { dateStyle: 'full', timeStyle: 'short' })
```

Monthly dates: `start.add({ months: n })` from the first date each time, never from the previous one. On older browsers and Node before 26, import it from `temporal-polyfill`.

> **Should.** `Temporal` since December 2026.

### Progress tied to scrolling

```css
@media (prefers-reduced-motion: no-preference) {
  .bar { transform-origin: 0 50%; animation: grow linear both; animation-timeline: scroll() }
}
@keyframes grow { from { scale: 0 1 } }
```

Declare `animation-timeline` after `animation`, which resets it. Never hide text until it is scrolled to: print, search and slow phones then show nothing.

> **Should.** Since October 2026.
