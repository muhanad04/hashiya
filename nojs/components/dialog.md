# Dialog

A modal window, including confirmations, drawers and bottom sheets. The page behind it cannot be used until it closes.

## Choose

- Use one when the person must decide or finish something before going on.
- If they may need to look at the page while answering, use an inline section, a separate page or a [popover](popover-and-tooltip.md).
- For a delete that can be undone, delete at once and offer Undo. A confirmation that appears every time is soon pressed without reading.

## Build on

`<dialog>` opened with `showModal()`. It gives you the top layer, an inert page, Escape, `role="dialog"` with `aria-modal`, and focus returned to where it was. In React, Radix or Base UI are good reasons to skip the rest of this list. What the element does **not** give you:

- **Scroll lock:** `html:has(dialog:modal) { overflow: hidden }`, with `scrollbar-gutter: stable` on `html` so the page does not jump sideways.
- **Click outside to close:** `closedby="any"` (all major browsers since December 2026). For older ones, compare the click position with the dialog's box.
- **Exit animation:** needs `transition-behavior: allow-discrete` and `@starting-style`.
- **A place for focus when the opener is gone**, for example after deleting its row. Send focus to the next row or the list heading.

## Semantics

- `aria-labelledby` points to the visible title. Do not put `tabindex` on the `<dialog>` element itself.
- A confirmation of something destructive is `role="alertdialog"` with `aria-describedby` on the message.

## Focus

| Content | Focus goes to |
|---|---|
| A short form | The first field |
| Something that cannot be undone | The safe button |
| Long text | The heading, given `tabindex="-1"` |

Set it with `autofocus`. On a phone, focus in a text field opens the keyboard over half the dialog, so when there is something to read first, focus the heading. Tab stays inside. On close, focus returns to the opener.

## Keyboard

Escape closes the top dialog only. Enter submits its form. If closing would lose typed work, keep the work or ask first.

## Words

The title names the act and the object: "Delete invoice 1042?". The buttons repeat the verb, "Delete invoice" and "Keep invoice". "Yes", "No" and "OK" make people read the title twice.

## Size

`max-block-size: calc(100dvh - 2rem)`. The body scrolls and the title and actions stay visible. Add `overscroll-behavior: contain` to the scrolling part.

## Motion

Enter in 150 to 250 ms with ease-out, leave faster. With reduced motion, fade or do nothing.

## Drawer

- On a phone it covers most of the page, so it is modal there: open it with `showModal()`. Left open beside the page on a wide screen, it is an ordinary column, not an overlay. A drawer that covers the page while Tab goes on behind it is the usual fault.
- It slides from a logical side, and `translate` has no logical form. Set the sign once: `--from: 100%` and `:dir(rtl) { --from: -100% }`. A drawer placed with `inset-inline-end` and moved with a fixed `translate: 100%` crosses the whole page in Arabic.
- Swipe to close follows the finger and has a button beside it.

## Edge cases

- The request fails: stay open, keep the input, show the reason inside.
- Slow request: Escape and Cancel must say whether the action is still going ahead.
- A dialog that opens another dialog: one level of confirmation at most.
- A toast raised while a dialog is open sits behind it unless it is also in the [top layer](../interface/overlays.md).

## Accept when

- [ ] Tab and Shift+Tab never reach the page behind.
- [ ] Escape closes it and focus is back on the opener, or on a named place if the opener is gone.
- [ ] The page behind does not scroll and does not shift.
- [ ] At 320 px wide and 400 px tall, the title and both actions can be reached.
- [ ] A failed save leaves the dialog open with the input kept.

## Sources

[MDN: dialog](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog) · [APG: Modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) · [WCAG 3.3.4 Error prevention](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data)
