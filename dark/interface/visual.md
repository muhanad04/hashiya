# Hierarchy, type, colour and icons

How a screen shows what matters first, and stays readable. To choose a look, read [direction](direction.md).

### Name the one thing, then make it win

Before styling, say which element should be seen first, second and third. Give the first a clear advantage in one or two ways, size, weight, colour or space, and quieten the rest. When everything is strong, nothing is.

> **Should.**
> **Check:** blur the screenshot. The first thing you can still find is the right one.

### Set type as a small system

- Body 16 px or more on the web. Three to five sizes in total, with clear steps between them.
- Line height about 1.5 for body and 1.05 to 1.25 for large headings.
- Lines of 45 to 90 characters: `max-inline-size: 65ch`.
- Two weights are usually enough. Two families at most.
- Large headings may take slightly tighter tracking, small capitals slightly looser. Never track Arabic.

> **Should.** Line length: [Practical Typography](https://practicaltypography.com/line-length.html). WCAG's stricter reading limit is 80 characters.
> **Check:** list all font sizes in the CSS. More than seven means the system leaked.

### Text survives the reader's settings

Sizes in `rem`, no fixed heights around text. Nothing is cut when line height is set to 1.5, letter spacing to 0.12 em, word spacing to 0.16 em and paragraph spacing to 2 em, or at 200% zoom.

> **Must.** [WCAG 1.4.12](https://www.w3.org/TR/WCAG22/#text-spacing), [1.4.4](https://www.w3.org/TR/WCAG22/#resize-text)

### Break lines on purpose

`text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs where supported. Keep a number and its unit together with a non-breaking space.

> **Should.** Balance is widely available. Pretty is not in Firefox yet and degrades safely.

### Give colours jobs

Name colours by role, `--text-muted`, `--surface-raised`, `--danger-text`, and let themes change the values. A ramp with fixed jobs for each step avoids guessing.

> **Should.** [Radix: Understanding the scale](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale) is a clear model. Exchange format, if tools need one: [Design Tokens 2025.10](https://www.designtokens.org/tr/2025.10/format/)
> **Check:** no raw hex value inside a component.

### Measure contrast in the real pairs

4.5:1 for text. 3:1 for large text (24 px, or about 18.7 px bold), and 3:1 for icons, input borders, focus rings and chart marks. Placeholder and "muted" text count as text.

> **Must.** [WCAG 1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum), [1.4.11](https://www.w3.org/TR/WCAG22/#non-text-contrast)
> **Check:** test each theme, each state, and text over images.

### Never let colour speak alone

Add a word, an icon or a shape to red and green.

> **Must.** [WCAG 1.4.1](https://www.w3.org/TR/WCAG22/#use-of-color)
> **Check:** view it in greyscale.

### Build the dark theme, do not invert

Raise surfaces by making them lighter, not by shadow. Reduce saturation of large areas. Set `color-scheme` so that form controls and scrollbars follow. Respect the system choice and remember an override.

> **Should.** `light-dark()` is widely available.
> **Check:** load the page in dark. There is no white flash.

### Align to shared edges, then trust the eye

Everything lines up with something. Then correct what maths gets wrong: a play triangle sits slightly toward its point, round shapes run slightly past square ones, and text in a button often needs a hair more space below or above. `text-box: trim-both cap alphabetic` removes the uneven font padding where supported.

> **Should.**
> **Check:** zoom to 400% on icon and label pairs.

### Icons come from one family

One stroke width, one corner style, one size grid. Draw at the size used, since a 24 px icon shrunk to 12 blurs. Give any icon that is not universally known a visible label. Close, search, menu and play can stand alone, with an accessible name.

> **Should.** [Lucide](https://lucide.dev/) is a safe default.

### Corners and shadows follow one light

An inner radius equals the outer radius minus the gap. Shadows share one direction and grow with height. If a surface is separated by colour or space already, it needs neither border nor shadow.

> **Should.**
