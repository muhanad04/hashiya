# Interface words

Labels, headings, errors and empty states.

### Say what it does, in the reader's words

Buttons are a verb and an object: "Send invoice". Headings say what is below them, so they make sense in a list of headings alone. No slogans, no "seamless", "unlock" or "effortless", no apology for a routine message.

> **Should.** [Google style: Highlights](https://developers.google.com/style/highlights)
> **Check:** read only the headings and buttons, top to bottom. The page still makes sense.

### One name for one thing

If it is a "client" in the menu, it is not a "customer" in the form or an "account" in the email. Keep a short word list in the project.

> **Must.**

### Lead with what the person needs

First the outcome, then what to do, then the reason if it helps. Most explanations can lose their first sentence.

> **Should.**

### Write links that stand alone

"Download the 2026 price list", not "click here". Do not give two links with different targets the same words.

> **Must.** [WCAG 2.4.4](https://www.w3.org/TR/WCAG22/#link-purpose-in-context)

### Errors: what happened, is my work safe, what now

"The file is larger than 10 MB. Choose a smaller one." Not "Upload failed (413)". See [states](states.md).

> **Must.**

### Empty states start something

Say what will appear here and offer the action that makes it appear. A drawing is optional and the action is not.

> **Should.**

### Numbers and dates are exact

"Due 6 January 2027" rather than "Due soon". Relative time is good for recent things, with the full date on hover and focus. Avoid 03/04/2026, since half your readers will swap it.

> **Should.** Use `Intl.DateTimeFormat` with a named month.

### Sentence case, and punctuation that means something

Capitalise the first word and names only. Use an ellipsis on a command that will ask for more: "Rename…". Leave full stops off labels and keep them on sentences.

> **Should.** Follow the product if it already does otherwise.

### Describe images by their purpose

`alt=""` when decorative. Otherwise say what the image tells the reader. A chart needs its conclusion and a table of its data nearby.

> **Must.** [WCAG 1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content)
