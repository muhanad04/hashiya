# Forms

From the first field to the confirmed result. For a single input, read [text field](../components/text-field.md).

### Use a real form with a real submit

`<form>` with a submit handler, so Enter works, password managers save, and the browser knows what is being sent.

> **Must.**
> **Check:** type in any field and press Enter.

### Let people submit, then explain

Keep the submit button enabled. On submit, check everything, show each error beside its field, and move focus. With one or two errors, focus the first bad field. In a long form, focus a summary at the top whose items link to the fields.

> **Should.** [GOV.UK: Error summary](https://design-system.service.gov.uk/components/error-summary/), [GOV.UK: Button](https://design-system.service.gov.uk/components/button/)
> **Check:** submit it empty with the keyboard. You land on something that says what to fix.

### Do not validate while someone is still typing

No errors on each key, and none on leaving a field. The exceptions are a character count, a password length, and a taken username checked after a pause. Once an error is showing, remove it as soon as the value is right.

> **Should.** [GOV.UK: Validation](https://design-system.service.gov.uk/patterns/validation/)

### Validate again on the server

The browser's checks help honest people. The server's checks are the rule. Return errors by field name, so the same places can show them.

> **Must.** [OWASP: Input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
> **Check:** send the request with curl and a bad value. It is refused with a field error, and nothing is written.

### One submit, one result

Ignore presses while a request is in flight, and send an [idempotency key](../engineering/reliability.md) made when the form opened, so that a retry after a lost response does not create a second order.

> **Must** for anything that creates or charges.
> **Check:** press Enter five times quickly. Then drop the first response and retry. One record exists.

### Ask for less

Every field needs a use today. Mark the optional ones, since most should be required. Do not ask twice for the same thing, and do not split what people think of as one: a single name field, a single phone field, a single code field.

> **Should.** Names: [W3C: Personal names](https://www.w3.org/International/questions/qa-personal-names). Many people have no family name, or have four parts.

### Group and order as people think

One column. Related fields under a heading. Labels above fields. Put the destructive or rare action away from the main one.

> **Should.**

### Keep the button bar where the thumb is

On phones the primary action is reachable with the keyboard open. Test it, because `100vh` layouts hide it. Use `dvh` units or let the page scroll.

> **Should.**
> **Check:** on a phone, focus the last field and submit without closing the keyboard.

### Prepare for the session ending

Before a time limit runs out, warn, give at least 20 seconds, and let people extend with one press. After signing in again, bring them back to the filled form.

> **Must** where there is a limit. [WCAG 2.2.1](https://www.w3.org/TR/WCAG22/#timing-adjustable)

### After success, show what was made

Go to the new thing, or say what was created with a link to it. Clear the form only then. Reloading must not submit again.

> **Should.**
