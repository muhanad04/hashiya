# Checkbox, radio and switch

Controls that hold a yes, a no, or one of a few.

## Choose

| The person is | Use |
|---|---|
| Agreeing or picking, and will press Save | Checkbox |
| Turning something on right now | Switch |
| Picking exactly one of a few | Radio group |

A switch in a form with a Submit button leaves people unsure whether it has already applied. Use a checkbox there.

## Build on

`<input type="checkbox">`, `<input type="checkbox" role="switch">` and `<input type="radio">`. Restyle with `appearance: none`, or tint with `accent-color`. Do not rebuild them from `<div>`.

## Semantics

- A group sits in `<fieldset>` with a `<legend>` that asks the question.
- The label states what is true when it is on: "Email me about replies". Not "Disable emails", which makes off mean on.
- The switch label does not change with its state.
- The half state of a "select all" box is set in script with `input.indeterminate = true`. There is no attribute for it.

## Keyboard

Space toggles a checkbox or switch. A radio group is one tab stop, and arrows move and select inside it.

## Pointer and touch

The label is part of the target, with no dead gap between box and text. The row is at least 24 px tall, and 44 on touch.

## Switch that saves at once

Move it immediately, send the change, and if it fails move it back and say why beside it. Quick double toggles must end in the state that is shown: send the latest value, not a "flip" command. See [states](../interface/states.md).

## Look

- State shows by shape or position as well as colour. The unchecked border has 3:1 contrast.
- In right-to-left the switch thumb moves the other way. Use `inset-inline-start` or `:dir(rtl)`.
- In forced-colours mode, backgrounds vanish. Give the box and mark borders or system colours.

## Accept when

- [ ] Clicking the text toggles the box.
- [ ] On and off are distinguishable in greyscale.
- [ ] A failed save returns the switch and explains.
- [ ] Toggling five times fast ends with screen and server agreeing.

## Sources

[NN/g: Toggle switch guidelines](https://www.nngroup.com/articles/toggle-switch-guidelines/) · [APG: Switch](https://www.w3.org/WAI/ARIA/apg/patterns/switch/) · [APG: Radio group](https://www.w3.org/WAI/ARIA/apg/patterns/radio/) · [WCAG 1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast)
