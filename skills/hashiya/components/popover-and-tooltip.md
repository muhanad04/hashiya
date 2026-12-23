# Popover and tooltip

Small content attached to a control. A tooltip describes. A popover holds things to read or use.

## Choose

- **Tooltip:** a name for an icon button, or a keyboard shortcut. Plain text, nothing to click.
- **Popover:** filters, a date picker, a profile card. Opens on click and stays.
- **Neither:** anything needed to finish the task. Put it on the page.

Touch has no hover. If the information matters on a phone, a tooltip is the wrong place for it.

## Build on

The `popover` attribute: `auto` closes on Escape and outside click and closes others, `manual` does neither, and `hint` is made for tooltips and leaves open popovers alone (all major browsers since December 2026). It handles the top layer, not position. Position with CSS anchor positioning or Floating UI.

## Tooltip rules

- `role="tooltip"`, with `aria-describedby` on the control. If the tooltip is the control's only name, use `aria-label` on the control instead.
- It appears on hover **and** on keyboard focus.
- Three things must hold: Escape hides it without moving the pointer, the pointer can move onto it, and it stays until dismissed.
- Wait 600 to 700 ms before the first one. When moving to a neighbouring control within about 300 ms, show the next one at once with no animation.
- Never put it on a `disabled` button. That button takes no focus, so its reason stays hidden.

## Popover rules

- The opener is a button with `aria-expanded`. Focus moves in only when there is something to use inside.
- It is not modal: the page stays usable and Tab can leave. If the page must wait, it is a [dialog](dialog.md).
- Escape closes the innermost layer only, then focus returns to the opener.

## Position

Flip, then shift, then limit the height and scroll inside. Hide it when its anchor scrolls out of view. Animate from the anchor side.

## Edge cases

- A long word or an Arabic translation is wider than the design. Use `max-inline-size` and wrap.
- Hover content that opens over the control and causes flicker: leave a small bridge, not a gap.
- 200% zoom and 320 px width: still fully inside the viewport.

## Accept when

- [ ] The tooltip works with the keyboard alone and closes with Escape.
- [ ] The pointer can travel onto the tooltip without losing it.
- [ ] Nothing in a tooltip is needed to complete the task on a phone.
- [ ] A popover near every edge stays inside the viewport and is never clipped by its parent.

## Sources

[WCAG 1.4.13 Content on hover or focus](https://www.w3.org/TR/WCAG22/#content-on-hover-or-focus) · [APG: Tooltip](https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/) · [MDN: Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API) · [NN/g: Tooltip guidelines](https://www.nngroup.com/articles/tooltip-guidelines/). Delays are the defaults in Base UI (600) and Radix (700, then 300).
