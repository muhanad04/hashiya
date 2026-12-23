# Button

For anything that performs an action: submit, open, toggle, delete.

## Choose

- An action is a `<button>`. A change of address is an `<a href>`, so that open-in-new-tab, copy link and the status bar work. A styled `<div>` is neither.
- A setting that takes effect at once is a [switch](toggle.md). A button that opens a list of actions is a [menu](menu.md).

## Build on

Native `<button type="button">`. The default type is `submit`, so a button inside a form submits it unless you say otherwise. In React, React Aria's `Button` is worth its weight only when you need long press or press events that behave the same across mouse, touch and screen readers.

## Semantics

- The accessible name contains the visible text. An icon-only button needs `aria-label`, and its icon gets `aria-hidden="true"`.
- A button that stays pressed uses `aria-pressed`. Its label does not change with the state, because "Unmute, pressed" says the opposite of what is true.
- A button that opens something carries `aria-expanded`, or `aria-haspopup` for a menu or dialog.

## States

| State | What must be true |
|---|---|
| Hover | Styled inside `@media (hover: hover)`, or it sticks after a tap |
| Focus | Visible ring from `:focus-visible`, 3:1 against its background |
| Pressed | Responds on pointer down, acts on release |
| Busy | Same width, same place, still focusable, repeat presses ignored |
| Failed | The button is usable again and the reason is written beside it |
| Disabled | Used rarely. The reason is readable without hovering |

- **Busy:** set `aria-disabled="true"` and return early in the handler. The `disabled` attribute on the focused button drops keyboard focus to the page.
- **Width:** put both labels in one grid cell and hide one with `visibility: hidden`, so the button is always as wide as the longer label.
- **Spinner:** wait about 150 ms before showing it, or fast requests flash. This is a starting value.
- **Disabled submit:** prefer an enabled button that explains what is missing when pressed. A disabled button gives no reason and often fails contrast.

## Keyboard

Enter and Space both activate it. You get this free from `<button>` and must write it for anything else.

## Pointer and touch

- Act on `click`, never on `mousedown` or `touchstart`. The person can then slide off to change their mind.
- At least 24 by 24 CSS px, or spaced so that 24 px circles do not overlap. Aim for 44 by 44 on touch screens. Enlarge the hit area with a pseudo-element when the drawing must stay small.
- `touch-action: manipulation` stops double-tap zoom on repeated presses. `user-select: none` is right here and wrong on text.

## Motion

Press feedback 70 to 110 ms on `transform` or `background-color`. No entrance animation.

## Edge cases

- Double click and Enter held down: guard with an in-flight flag, and make the server [idempotent](../engineering/reliability.md) as well, because the flag dies with the page.
- Long or translated labels wrap instead of being cut off.
- Windows high contrast: keep a transparent border, which becomes visible there.

## Accept when

- [ ] Ten fast clicks on the submit button send one request.
- [ ] Width and position are identical at rest and while busy.
- [ ] After a failed request, focus is still on the button and the reason is on screen.
- [ ] It works with Enter, with Space and with a tap, and its focus ring is visible.
- [ ] A screen reader hears a name that contains the visible label.

## Sources

[MDN: button](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button) · [APG: Button](https://www.w3.org/WAI/ARIA/apg/patterns/button/) · [WCAG 2.5.8 Target size](https://www.w3.org/TR/WCAG22/#target-size-minimum) · [WCAG 2.5.2 Pointer cancellation](https://www.w3.org/TR/WCAG22/#pointer-cancellation) · [GOV.UK: Button](https://design-system.service.gov.uk/components/button/) · [React Aria: Building a button](https://react-aria.adobe.com/blog/building-a-button-part-1)
