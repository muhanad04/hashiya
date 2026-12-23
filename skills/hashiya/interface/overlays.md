# Overlays and layers

Shared rules for dialogs, menus, popovers, tooltips and toasts. The files under `components/` cover each one.

### Use the top layer, not a bigger z-index

`<dialog>` with `showModal()` and elements with the `popover` attribute are drawn above everything and are never clipped by a parent. That ends most z-index trouble. Inside the ordinary page, keep one short list of named layers:

```css
:root { --z-sticky: 10; --z-dropdown: 20; --z-overlay: 30; --z-toast: 40; }
```

> **Should.** Dialog is widely available, popover since January 2025.
> **Check:** `rg "z-index:\s*\d{3,}"` finds nothing.

### Know what traps a layer

`transform`, `filter`, `opacity` below 1, `will-change`, `isolation` and `contain` all create a stacking context, and a child cannot climb out of it. If an element refuses to come forward, look at its ancestors before raising its number. `overflow: hidden` on an ancestor clips anything positioned inside.

> **Must** know. [MDN: Stacking context](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_context)

### One Escape closes one layer

The innermost open layer closes and focus returns to what opened it. Native popovers and dialogs keep this order. If you handle the key yourself, keep a single stack and one listener. Do not add a listener for each component.

> **Must.**
> **Check:** open a menu inside a dialog and press Escape twice.

### Decide who owns the page

| Overlay | Page behind | Focus | Click outside |
|---|---|---|---|
| Modal dialog | Inert, scroll locked | Stays inside | Closes if nothing would be lost |
| Menu, popover | Usable | Moves in, may leave | Closes |
| Tooltip | Usable | Does not move | Closes |
| Toast | Usable | Does not move | Nothing |

> **Must.**

### A click that closes should only close

Closing on `pointerdown` lets the matching `click` land on what was underneath. Either close on `click`, or stop that one click. Text selection that starts inside and ends outside must not close the layer.

> **Must.**
> **Check:** open a menu over a Delete button, and click where Delete is.

### Stay inside the viewport

Flip to the other side, shift along the edge, then limit the height and scroll inside. Recalculate on scroll, on resize and when the content changes size. The on-screen keyboard counts as an edge.

> **Must.** CSS anchor positioning with `position-try-fallbacks` does this in all major browsers since December 2026. Otherwise [Floating UI](https://floating-ui.com/docs/getting-started).

### Lock scrolling without a jump

Lock only for modals. Keep the scrollbar's space with `scrollbar-gutter: stable`. Restore the exact position. With nested modals, unlock when the last one closes.

> **Should.**

### Leave no orphans

When the opener is removed or the route changes, close its overlay. Navigating with Back closes a full-screen overlay on phones before it leaves the page.

> **Should.**
