# Select and combobox

Choosing a value from a list. They look alike and behave differently, so pick before building.

## Choose

| Situation | Use |
|---|---|
| Up to about 5 options | Radio buttons, all visible |
| About 6 to 15, known by position | Native `<select>` |
| Longer, or people know the name | Combobox: a text field that filters a list |
| Several values | Checkboxes for short lists, combobox with chips for long ones |
| Free text with suggestions | Combobox that accepts what was typed |

The counts are starting points, not limits.

## Build on

- **Select:** the native element. It brings type-ahead, the phone's own picker, form submission and screen reader support. Styling the open list with `appearance: base-select` works in Chrome, Edge and Safari 27, not yet in Firefox, so treat it as an enhancement.
- **Combobox:** a library. Base UI, React Aria, Downshift or Ariakit. This is the hardest common control to get right by hand. Then compare it with the keyboard table below. Downshift, for one, moves the list on Home and End and picks the active option on Tab, so turn both off.

## Semantics

The input has `role="combobox"`, `aria-expanded`, `aria-controls` and `aria-autocomplete`. The popup is `role="listbox"` with `role="option"` children. DOM focus stays in the input and `aria-activedescendant` names the active option.

## Keyboard

| Key | Effect |
|---|---|
| Down, Up | Open, then move the active option |
| Enter | Accept the active option. With none active, do nothing, unless the field is a search that submits |
| Escape | Close the list. A second press may clear the text |
| Home, End, Left, Right | Move the text cursor, not the list |
| Tab | Leave, keeping the committed value |

## Text entry

- **Input method editors:** ignore key handling while `event.isComposing` is true. Otherwise Enter, pressed to accept a Japanese or Chinese character, picks an option.
- **Matching:** ignore case and accents. For Arabic, also apply the [search folding rules](../interface/arabic.md).
- **Leaving with unmatched text:** if only listed values are allowed, return to the last valid value and say so. Never keep text that looks chosen but is not.

## Remote options

Debounce by about 200 ms, abort the previous request, and ignore any response that is not for the current text. What to show while the next answer loads depends on the cost of a wrong pick:

- **High**, such as a customer, a payee or a recipient: clear the list as soon as the text changes.
- **Low**, such as a tag or a search suggestion: keep the old options, dimmed, and accept no pick until the answer arrives.

Tell apart "type to search", "no match for 'xyz'" and "could not load, try again". Announce the result count in a `role="status"` element.

## Pointer and touch

Use `pointerdown` with `preventDefault()` on options, or the input blurs before the click lands. Highlight on pointer move rather than enter, so a list that opens under a still pointer does not steal the active option.

## Accept when

- [ ] Type, arrow, Enter: the value is chosen and the form is not submitted.
- [ ] Slow responses that arrive out of order never show results for older text.
- [ ] The active option is always scrolled into view.
- [ ] Typing with an input method editor never selects by accident.
- [ ] Empty, loading, no match and failed each look different.
- [ ] The chosen value, not the typed text, is what gets submitted.

## Sources

[APG: Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/) · [APG: Listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/) · [MDN: Customizable select](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select) · [MDN: isComposing](https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/isComposing)
