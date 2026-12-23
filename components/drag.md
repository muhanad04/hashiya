# Drag, slider and resize

Anything that follows the pointer: reordering, sliders, split panes, canvases.

## Choose

Every drag needs another way to do the same thing with single presses: Move up and Move down, a "Move to" menu, or a number field. That is a WCAG AA rule, and it is also what keyboard and screen reader users will use.

## Build on

- One value on a line: `<input type="range">`.
- Sorting and dropping: Pragmatic drag and drop, dnd-kit or React Aria.
- A canvas or splitter of your own: Pointer Events, with the rules below.

## Pointer rules

- Call `setPointerCapture(event.pointerId)` on the element at press. Moves and release then arrive even outside the element or the window.
- End the drag on `pointerup`, `pointercancel` **and** `lostpointercapture`. The last two are the ones that leave items stuck to the pointer.
- A drag begins after about 4 px of movement with a mouse, so that clicks stay clicks. On touch, use a handle, or a press of about 250 ms, so that scrolling still works.
- Set `touch-action: none` on the handle only. On the whole list it kills scrolling.
- Ignore other pointers while one is dragging, and any button but the primary.
- While dragging, `user-select: none` on the page and `cursor: grabbing` everywhere.

## Movement

- Record the offset between pointer and item at the start and keep it. The item must not jump to centre itself on the pointer.
- Read positions in the event, write `transform` once per animation frame.
- Give snap points two thresholds, in at 8 px and out at 12 for example. With a single one the item flickers between two places.
- Scroll the container when the pointer nears its edge, faster the closer it is.

## Keyboard

| Control | Keys |
|---|---|
| Slider, splitter | Arrows step, Home and End jump, Page Up and Down take larger steps |
| Sortable item | Space or Enter picks up, arrows move, Space drops, Escape puts it back |

A splitter is `role="separator"` with `tabindex="0"`, `aria-valuenow` and a label. Announce pick-up, position and drop in a live region.

## Finishing

Show where it will land before release. Save on drop, not on every move. Escape restores the original order. If saving fails, put it back and say so. Store order as a sortable key between neighbours rather than renumbering every row.

## Accept when

- [ ] Release outside the window, and the drag has ended when you come back.
- [ ] The list can still be scrolled with a finger.
- [ ] A click on an item is never taken for a drag.
- [ ] The same reorder can be done with the keyboard and with single taps.
- [ ] Escape in mid-drag restores everything.

## Sources

[WCAG 2.5.7 Dragging movements](https://www.w3.org/TR/WCAG22/#dragging-movements) · [MDN: setPointerCapture](https://developer.mozilla.org/en-US/docs/Web/API/Element/setPointerCapture) · [MDN: touch-action](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/touch-action) · [APG: Slider](https://www.w3.org/WAI/ARIA/apg/patterns/slider/) · [APG: Window splitter](https://www.w3.org/WAI/ARIA/apg/patterns/windowsplitter/). Distances and delays are starting values.
