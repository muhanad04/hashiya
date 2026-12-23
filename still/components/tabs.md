# Tabs

Alternative views of one subject, one visible at a time.

## Choose

- Not for steps in order (use a wizard), for things people compare (show both), or for moving between pages. Page navigation is a list of links with `aria-current="page"`.
- If the labels do not fit on one line on a phone, consider a [disclosure](disclosure.md) or a select.

## Build on

A library primitive, or buttons plus the attributes below. There is no native element.

## Semantics

`role="tablist"` with a label, `role="tab"` with `aria-selected` and `aria-controls`, and `role="tabpanel"` with `aria-labelledby`. A panel with nothing focusable at its start gets `tabindex="0"`.

## Keyboard

| Key | Effect |
|---|---|
| Tab | To the selected tab, then to the panel. Not through every tab |
| Left, Right | Previous, next, wrapping. Swapped in right-to-left: `const step = (key === 'ArrowRight') === !row.matches(':dir(rtl)') ? 1 : -1` |
| Home, End | First, last |
| Enter, Space | Select, when arrows do not |

Let arrows select straight away only if the panel appears without a wait. Otherwise arrows move focus and Enter selects, so nobody triggers five requests on the way to the fifth tab.

## State

- Put the selected tab, and the sort or filter beside it, in the URL, so that reload, share and Back work. `history.replaceState` is enough when Back should leave the page.
- Keep what was typed and scrolled in the other panels. If a panel must unmount, store its state above it.

## Layout

- A label that turns bold when selected gets wider. Reserve the space with an invisible bold copy in the same grid cell.
- When tabs overflow, the row scrolls, the selected one is brought into view, and something shows that there is more.

## Motion

Move the indicator with `transform` in 150 to 250 ms. Panels switch at once. Draw it as a border, not only as a background colour, which disappears in Windows high contrast.

## Accept when

- [ ] One Tab press enters the row and the next leaves it.
- [ ] Arrow keys follow the visual direction in Arabic.
- [ ] Reload keeps the tab. Back returns to the previous one if you chose to record it.
- [ ] A half-filled form survives a visit to another tab.
- [ ] Changing tabs moves nothing in the tab row.

## Sources

[APG: Tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)
