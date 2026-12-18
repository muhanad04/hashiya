# Web interfaces

[Topic index](../README.md#find-a-concept)

## Native controls

A native HTML control provides semantics and built-in interaction. A styled element with an ARIA role can expose semantics, but the role alone doesn't give it keyboard behavior.

**Agent:** Use a native button for an action and a link for navigation. If native controls can't meet the interaction, record the specific gap and consult the matching pattern. Check the accessible name and keyboard activation in the actual page.

- **Guide** — [MDN: button](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button): native activation, form behavior, and naming; check browser compatibility for the attributes you use.
- **Guide** — [WAI-ARIA Authoring Practices: No ARIA is better than Bad ARIA](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/): what you take on when adding ARIA; pattern guidance, not a conformance certificate.

## Visible focus

Visible focus tells keyboard users where their next action will land. A focus indicator can be styled correctly and still disappear behind a sticky header or overlay.

**Agent:** Tab and Shift+Tab through the real interaction at a narrow viewport. Check that focus is visible and that author-created overlays don't fully obscure the focused control. Verify the behavior rather than looking only for a `:focus-visible` rule.

- **Standard** — [WCAG 2.2: Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible) and [Focus Not Obscured (Minimum)](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum): separate Level AA requirements; passing them doesn't establish overall conformance.

## Responsive reflow

Reflow keeps content usable as the available inline space shrinks, including when people zoom. A desktop grid squeezed into a phone-sized viewport can hide controls or force horizontal scrolling.

**Agent:** Test the actual page at a narrow width and with zoom. Check that text, controls, and error messages stay available without scrolling in two directions, except where the content genuinely needs a two-dimensional layout.

- **Standard** — [WCAG 2.2: Reflow](https://www.w3.org/TR/WCAG22/#reflow): size, zoom, and two-dimensional layout exceptions; adapt the test to the content's reading direction.

## Direction and localization

Localization changes language, formatting, and sometimes layout direction. Right-to-left layout doesn't mean reversing every icon or changing the internal order of an email address.

**Agent:** Set the correct language and base direction, use logical layout properties, and isolate mixed-direction user content where needed. Exercise the real flow in Arabic using names, numbers, and Latin fragments. Check reading order, input behavior, and wrapping rather than just alignment.

- **Guide** — [W3C Internationalization: Structural markup and right-to-left text](https://www.w3.org/International/questions/qa-html-dir): HTML direction and mixed-direction text; pair it with locale-aware formatting for dates, numbers, and currency.
