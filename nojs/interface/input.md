# Pointer, touch and keyboard

How the interface responds to hands, whichever tool they hold.

### Everything works from the keyboard

Tab reaches every control in reading order, and Enter or Space operates it. A composite such as a menu, tab row, toolbar or grid is **one** Tab stop with arrows inside. That is a roving `tabindex`: 0 on the current item, -1 on the others. Never use a positive `tabindex`.

> **Must.** [WCAG 2.1.1](https://www.w3.org/TR/WCAG22/#keyboard), [APG: Keyboard interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
> **Check:** put the mouse away and finish the main task.

### Focus is always visible, and always somewhere

- Style `:focus-visible` with an outline of at least 2 px and 3:1 contrast. Never remove an outline without a replacement.
- Sticky bars must not cover the focused element: set `scroll-padding`.
- When the focused element disappears, move focus to a sensible neighbour. If you do nothing, it falls to the top of the page.
- After a change of view in a single-page app, focus the new heading and update the title.

> **Must.** [WCAG 2.4.7](https://www.w3.org/TR/WCAG22/#focus-visible), [2.4.11](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum)
> **Check:** log `document.activeElement` after each close, delete and page change. It is never `BODY`.

### Targets are big enough

24 by 24 CSS px at least, or spaced apart. Aim for 44 by 44 for touch. Extend a small icon's hit area with padding or a pseudo-element, and leave no dead gap between neighbours in a list.

> **Must** for 24, [WCAG 2.5.8](https://www.w3.org/TR/WCAG22/#target-size-minimum). **Should** for 44, which is WCAG's AAA size and [Apple's default control size](https://developer.apple.com/design/human-interface-guidelines/accessibility).

### Hover adds, it never holds

Anything shown only on hover is missing on touch and keyboard. Show row actions on `:focus-within` as well, and always when `@media (hover: none)`. Wrap hover styles in `@media (hover: hover)`.

> **Must.**

### Use Pointer Events

One set of handlers for mouse, touch and pen. Use `event.pointerType` when behaviour must differ. Decide by the event, not by the device, because many laptops have both. For dragging, read [drag](../components/drag.md).

> **Should.**

### Text can be selected unless it is a control

`user-select: none` on buttons, tabs, handles, toolbars and canvases. Leave everything people may want to copy alone: paragraphs, errors, table values, IDs, measurements, code. Never put it on `body`.

> **Must.**
> **Check:** copy an error message and an order number.

### Cursors tell the truth

| Cursor | For |
|---|---|
| `pointer` | Links. For buttons, follow the product and be consistent |
| `text` | Text that can be edited or selected |
| `grab`, `grabbing` | Before and during a drag |
| `col-resize`, `ew-resize`, `ns-resize` | Splitters and edges |
| `crosshair` | Placing a point on a canvas |
| `not-allowed` | Only where someone is actually trying, such as a bad drop target |

During a drag, set the cursor on the whole page, or it flickers as the pointer crosses other elements.

> **Should.**

### Shortcuts do not trap people

Shortcuts of a single letter fire only when their component has focus, or can be turned off. Skip shortcuts while someone types in a field and while `event.isComposing` is true. Do not take over the browser's own. Match on `event.key` for letters and `event.code` for positions, because layouts differ, and offer a list.

> **Must.** [WCAG 2.1.4](https://www.w3.org/TR/WCAG22/#character-key-shortcuts)

### Test the awkward moments

Press twice, press during the animation, press and slide off, release outside the window, rotate the phone halfway, switch tabs halfway, get a slow answer, get two answers in the wrong order, lose the network.

> **Must** for the main action.
