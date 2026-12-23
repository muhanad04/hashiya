# Toast and status message

A short message about something that happened, shown without taking focus.

## Choose

Most toasts can be deleted.

| What happened | Show it |
|---|---|
| The result is visible, such as a new row | Nowhere else |
| The changed row left the view because of a filter | Toast that names it, with a way to see it |
| A field is wrong | Beside the field |
| An action failed | Beside the action, staying until dealt with |
| Something finished in the background | Toast, plus a place to find it later |
| A reversible delete | Toast with Undo |

GitHub's design system advises against toasts altogether, because they vanish before some people read them and sit far from what caused them.

## Build on

A library such as Sonner, or a container with `role="status"` that is on the page **before** the message is put into it. An element added together with its text is often not announced. Use `role="alert"` only for problems that cannot wait.

## Behaviour

- Never moves focus.
- A message that carries an action or an error stays until dismissed. Others stay at least 5 seconds, longer for longer text. The figure is a starting value.
- The timer pauses on hover, on focus inside and when the tab is hidden.
- The action also exists somewhere permanent, because the toast will be missed.
- Several in a row stack or merge: "3 files uploaded".
- Undo really undoes: delay the delete or keep the record, and do not fake it in the interface.

## Position

Near where people look and never over the primary action or the phone's bottom bar. To appear above an open modal it must also be in the [top layer](../interface/overlays.md), using `popover="manual"`.

## Motion

In 200 to 250 ms, out 150. When one leaves, the others move to their place smoothly. Swiping follows the finger, and a short swipe springs back.

## Accept when

- [ ] A screen reader announces it once and focus does not move.
- [ ] Keyboard users can reach the action before it disappears.
- [ ] No error exists only in a toast.
- [ ] Ten quick events do not cover the page.

## Sources

[Primer: Toasts](https://primer.style/accessibility/toasts) · [WCAG 4.1.3 Status messages](https://www.w3.org/TR/WCAG22/#status-messages) · [WCAG 2.2.1 Timing adjustable](https://www.w3.org/TR/WCAG22/#timing-adjustable) · [MDN: ARIA live regions](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions)
