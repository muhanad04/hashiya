# Disclosure and accordion

A heading or button that shows and hides a section.

## Choose

- For content that most people skip. If most people open it, show it.
- Never hide an error, a price or a required field in a closed section.
- Navigation dropdowns are disclosures that contain links.

## Build on

`<details>` and `<summary>`. Giving several `<details>` the same `name` keeps one open at a time (all major browsers since September 2024). Allow several open unless space forces you, because people compare.

## Semantics

Rebuilding it only for the animation is not a reason: [`::details-content`](../interface/recipes.md) animates the real one. If you must build it: a `<button aria-expanded>` inside the right heading level, with nothing else in the heading. `aria-controls` is optional. Closed content is really hidden with `hidden`, not only squeezed to zero height, or keyboard focus falls into it.

## Keyboard

Enter and Space toggle. Every header is in the tab order. No arrow keys needed.

## Find in page

People search a help page with the browser, not by opening twelve answers. A closed `<details>` is searched and opened by itself. In your own version, `hidden="until-found"` does the same. Chrome, Edge and Firefox support it. Safari does not and simply keeps it hidden, so it is safe to add. `visibility: hidden` and zero height are never found.

## Motion

- Animate `grid-template-rows` from `0fr` to `1fr`. Code: [recipes](../interface/recipes.md). `interpolate-size` is still Chromium only.
- 150 to 250 ms, and pressing again halfway reverses from where it is. CSS transitions do this. Keyframe animations restart.
- Rotate the chevron by its meaning, and mirror a sideways one in right-to-left.

## Edge cases

- Opening one section while another above it closes moves the clicked header off screen. Keep the header still.
- Content that loads on opening keeps its box from jumping twice.
- Printing: open everything.

## Accept when

- [ ] Tab never lands inside a closed section.
- [ ] Rapid presses leave it in the right state with no jump.
- [ ] The clicked header stays under the pointer.
- [ ] A link to an anchor inside a closed section opens it.

## Sources

[MDN: details](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/details) · [APG: Disclosure](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/) · [APG: Accordion](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/)
