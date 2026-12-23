# Text field

One labelled input. For a whole form, with submit and error summary, also read [forms](../interface/forms.md).

## Choose

- More than one line expected: `<textarea>` with `field-sizing: content`, so that it grows.
- The answer is one of a known list: a [select or combobox](select-and-combobox.md).
- A date people know by heart, such as a birthday: three short fields or one text field. A calendar suits a date near today.

## Build on

Native `<input>` and `<textarea>` with a real `<label for>`.

## Semantics

- The label is always visible. A placeholder disappears on the first key, so it cannot be the label, the hint or the format.
- `aria-describedby` lists the hint first, then the error. `aria-invalid="true"` appears only once there is an error.
- `autocomplete` carries the right token: `name`, `email`, `tel`, `street-address`, `one-time-code`, `current-password`, `new-password`. When staff type someone else's details, use `off`, or the browser offers their own.

## Pick the right keyboard

| Value | Markup |
|---|---|
| Whole number, code, card | `type="text" inputmode="numeric"` |
| Money, decimals | `type="text" inputmode="decimal"` |
| May be negative | `type="text"`, no `inputmode`. Some keypads have no minus |
| Email, phone, link | `type="email"`, `tel`, `url` |
| Search | `type="search"` with `enterkeyhint="search"` |

Avoid `type="number"`: the scroll wheel changes the value, and letters give no feedback.

## Behaviour

- **Paste:** always allowed, and cleaned afterwards. Trim spaces, accept separators in phone and card numbers, and accept [Arabic digits](../interface/arabic.md). Do not cut pasted text with `maxlength`; show a count and an error.
- **Never rewrite while typing** in a way that moves the cursor. Format on blur.
- **Input method editors:** do not act on Enter while `event.isComposing` is true.
- **Password:** the show button is `type="button"`, keeps the cursor where it was, and says its state. Allow paste and password managers.
- **One-time code:** one field with `autocomplete="one-time-code"`, not six boxes.
- **Direction:** `dir="auto"` for free text, `dir="ltr"` for email, phone, URL and codes.

## Errors

Validate on submit, not on every key or on leaving the field. After an error has been shown, clear it as soon as the value becomes valid. Say what to do: "Enter a date like 27 3 2026", not "Invalid date".

## Layout

- Focus and error styles change colour, outline or shadow. A border that grows from 1 to 2 px moves the page.
- Text is at least 16 px on phones. Below that, iOS zooms the page on focus.
- Field width hints at the length of the answer.

## Accept when

- [ ] The label is still readable with a value typed in.
- [ ] A password manager fills it, and paste works.
- [ ] Focus, error and autofill cause no movement of anything else.
- [ ] A screen reader hears label, hint and error in that order.
- [ ] The error text alone tells a stranger how to fix it.

## Sources

[GOV.UK: Text input](https://design-system.service.gov.uk/components/text-input/) · [WCAG 1.3.5 Identify input purpose](https://www.w3.org/TR/WCAG22/#identify-input-purpose) · [WCAG 3.3.3 Error suggestion](https://www.w3.org/TR/WCAG22/#error-suggestion) · [WCAG 3.3.8 Accessible authentication](https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum) · [NIST 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html)
