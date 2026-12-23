# Arabic, right-to-left and mixed text

For any product used in Oman or the wider region, and for any product that shows people's own text.

### Say the language and direction in the HTML

`<html lang="ar" dir="rtl">`. Direction is meaning, so it belongs in the markup and not in CSS. Mark a passage in another language with its own `lang`.

> **Must.** [W3C: Structural markup and right-to-left](https://www.w3.org/International/questions/qa-html-dir)

### Write the layout once

Use `margin-inline`, `padding-inline-start`, `inset-inline-end`, `border-start-start-radius`, `text-align: start`. Flex and grid follow `dir` without help. For the few things without a logical form, such as `transform: translateX()`, gradients and shadows, use `:dir(rtl)`.

> **Must.**
> **Check:** `rg "margin-(left|right)|padding-(left|right)|text-align:\s*(left|right)|[^-](left|right):"` and explain what is left.

### Mirror what points along the text

| Mirror | Keep |
|---|---|
| Back, next, chevrons, breadcrumbs | Play, pause, media progress |
| Lists with bullets, indents, quote bars | Clocks, ticks, logos |
| Progress bars, sliders, step indicators | Phone numbers, code, maps |
| Swipe directions and arrow keys in tabs | Most charts with a time axis. Ask the client |

> **Should.**

### Isolate anything of unknown direction

A Latin name, a price or an order number inside an Arabic sentence can reorder the punctuation around it. Wrap inserted values in `<bdi>`, or use `dir="auto"` on the element that shows or takes people's text. In plain strings, use the isolates U+2068 and U+2069.

> **Must.**
> **Check:** `طلب رقم INV-1042 (مدفوع)` keeps its brackets in the right places.

### Keep these left to right

Phone numbers, emails, URLs, file paths, card and IBAN numbers, code and times with a colon. Use `dir="ltr"` on the value, and align it with the layout. Without it, the groups of `+968 9123 4567` appear in reverse order, with the plus sign at the wrong end.

> **Must.**

### Set Arabic type on its own terms

- **Never** use `letter-spacing` on Arabic. The letters join, and tracking pulls the words apart. Reset it: `:lang(ar) { letter-spacing: 0 }`.
- No fake italics and no capitals. Emphasise with weight or colour.
- Give it more line height than Latin, about 1.7 to 1.9 for body, since marks and tails reach further. Often one size larger too.
- Do not cut heading boxes close with `overflow: hidden`, or dots and tails disappear.
- Choose a typeface with real Arabic: IBM Plex Sans Arabic, Noto Naskh, Readex Pro, Markazi Text. Check the weights you use exist in Arabic, or the browser will thicken them itself.

> **Must** for tracking: [W3C: Arabic layout requirements](https://www.w3.org/TR/alreq/). **Tune** the rest by eye with an Arabic reader.

### Let Intl format numbers, money and dates

```js
new Intl.NumberFormat('ar-OM', { style: 'currency', currency: 'OMR' }) // ١٬٢٣٤٫٥٠٠ ر.ع.
```

- The Omani rial has **three** decimals: 1.500, not 1.50. So do the Kuwaiti and Bahraini dinars.
- `ar-OM`, `ar-SA` and `ar-EG` give Arabic-Indic digits (٠١٢), while `ar-AE` and plain `ar` give 012. Choose on purpose with `ar-OM-u-nu-latn`, and be consistent across the product.
- In Oman the weekend is Friday and Saturday. Calendars for Oman begin on Saturday in the locale data, and many offices prefer Sunday, so ask.

> **Must** for decimals. Read from the Unicode locale data in Node 22 (CLDR 48). That data changes, so check in your runtime.

### Accept digits in either form

People type ٩١٢٣ and 9123. Convert Arabic-Indic (U+0660 to U+0669) and Persian (U+06F0 to U+06F9) digits, and the separators ٫ and ٬, before validating. `Number('٥')` is `NaN`.

> **Must.**

### Use all six plural forms

Arabic has zero, one, two, few, many and other. `count === 1 ? a : b` cannot express them. Use ICU messages or `Intl.PluralRules('ar')`.

> **Must.**
> **Check:** 0, 1, 2, 3, 11 and 100 each read correctly.

### Fold letters for search, not for storage

Store what was typed. In a separate search key, remove the short vowels and tatweel (U+064B to U+0652, U+0640), treat أ إ آ ٱ as ا, and usually ى as ي and ة as ه. Show the original.

> **Should.** Folding ة and ى finds more and confuses some words, so rank exact matches first.
> **Check:** searching `احمد` finds `أحمد`.

### Never build sentences from pieces

`"You have " + n + " new " + type` cannot be translated. Use one whole message with named values. Allow for text that is longer or taller than the English, and do not put words in images.

> **Must.**

### Ask an Arabic reader

A mirrored screenshot proves layout. It does not prove that the words are natural.

> **Should.**
