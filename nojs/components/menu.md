# Menu

A button that opens a short list of **actions**: rename, duplicate, delete.

## Choose

- Choosing a value to keep is a [select](select-and-combobox.md), not a menu.
- Site navigation that drops down is a [disclosure](disclosure.md) holding links. `role="menu"` there makes screen readers announce an application menu and hides the links from their link list.
- Fewer than three actions usually fit as plain buttons.

## Build on

There is no native element for this. Use Radix, Base UI, React Aria, Bits UI or Reka UI. If you must write it: a `<button popovertarget>` and a `popover` container give you Escape, outside click and the top layer, and you still owe everything under Keyboard. Place it with CSS anchor positioning (all major browsers since December 2026) or Floating UI.

## Semantics

Button: `aria-haspopup="menu"` and `aria-expanded`. Container: `role="menu"` labelled by the button. Children: `menuitem`, `menuitemcheckbox` or `menuitemradio`, and nothing else that takes focus.

## Keyboard

| Key | On the button | In the menu |
|---|---|---|
| Enter, Space | Open, focus first item | Activate, close |
| Down, Up | Open on first, or last | Next, previous, wrapping |
| Home, End | | First, last |
| A letter | | Next item starting with it |
| Escape | | Close, focus the button |
| Tab | | Close and move on |
| Right, Left | | Open, close a submenu. Swapped in right-to-left |

Exactly one item is in the tab order at a time. Unavailable items stay reachable with `aria-disabled`, so people can learn that they exist.

## Pointer and touch

- Close on pointer press outside, and do not let that press also activate what is underneath.
- Give submenus a forgiving path: a pointer travelling diagonally toward the submenu must not close it.
- On touch, rows are at least 44 px tall and there is no hover-only submenu.

## Position

Prefer below the button and aligned to its start edge. Flip when there is no room, shift to stay inside the viewport, and scroll inside when taller than the space. Open from the button's corner with `transform-origin`.

## Motion

Open in 100 to 150 ms, close in 75 to 100 ms. A menu used dozens of times a day may do better with none.

## Edge cases

- An item that opens a dialog: close the menu first. When the dialog closes, focus the menu button, not the vanished item.
- Opening with Space: the key-up must not activate the first item.
- Destructive items come last, separated, and are named in full.

## Accept when

- [ ] Every row of the keyboard table works, with no mouse.
- [ ] Opened near each edge of the viewport, it stays fully visible.
- [ ] Inside a scrolling or `overflow: hidden` parent, it is not clipped.
- [ ] After Escape, and after choosing, focus is somewhere sensible and never on `<body>`.

## Sources

[APG: Menu button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/) · [APG: Menu and menubar](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/) · [APG: Focusability of disabled controls](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) · [Floating UI](https://floating-ui.com/docs/getting-started)
