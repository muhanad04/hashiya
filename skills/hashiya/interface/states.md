# States, loading and recovery

What the screen shows when things are empty, slow, wrong, old or half done. Most interfaces that feel broken were designed for one state.

### List the states before writing the component

| State | What the person needs to see |
|---|---|
| First use | What this is for, and one way to begin |
| No results | The search or filter that caused it, and a way to clear it |
| Loading | Something within a second, shaped like the result |
| Partly loaded | What has arrived, usable now |
| Failed | What failed in plain words, and Try again |
| Offline | That it is offline, and what still works |
| Out of date | The old data, with its time |
| Not allowed | Who can give access |
| Done | The result itself, or a short confirmation |

> **Must.** [NN/g: Visibility of system status](https://www.nngroup.com/articles/ten-usability-heuristics/)
> **Check:** force each state with a mocked response and look at it. "Empty", "failed" and "not allowed" must not share a message.

### Match the waiting signal to the wait

Under 1 second, show nothing extra. From about 1 to 10 seconds, use a skeleton for a whole view and a spinner for one part. Over 10 seconds, or for any upload or export, show real progress and let people leave. Feedback that a press was received is separate and appears within 100 ms.

> **Tune.** Limits of 0.1, 1 and 10 seconds: [NN/g: Response times](https://www.nngroup.com/articles/response-times-3-important-limits/). Skeletons: [NN/g](https://www.nngroup.com/articles/skeleton-screens/)
> **Check:** slow the network to 3G and to 200 ms. The first shows progress, the second does not flash.

### Keep old content while new content loads

When filters, pages or tabs change, leave the previous result on screen, dimmed, until the new one is ready. Replacing it with a skeleton loses the person's place and makes a fast app feel slow.

> **Should.** Stale-while-revalidate is built into TanStack Query and SWR.
> **Check:** change a filter on a slow network. The page height does not collapse.

### Never lose what someone typed

A failed request, an expired session, a closed tab or a Back press must not cost them their text. Keep the form filled after an error. Save long forms as a draft in the browser. Warn before leaving only when there is something unsaved.

> **Must.** Asking again for information already given: [WCAG 3.3.7](https://www.w3.org/TR/WCAG22/#redundant-entry)
> **Check:** submit with the network off, then sign out in another tab and submit again. The text is still there both times.

### Put the place in the URL

Filters, sort, page, tab, open record and search text belong in the address, so that reload, Back, bookmarks and sharing work. Open menus and hover states do not.

> **Should.**
> **Check:** copy the address into a new window. The same view appears.

### Restore the scroll position on Back

Lists that load on scroll must remember what was loaded, or Back drops people at the top.

> **Should.**
> **Check:** scroll 200 rows, open one, press Back.

### Show a change at once only when it is safe

Optimistic updates suit actions that nearly always succeed and are easy to reverse: like, rename, reorder, tick. Do not use them for payments, bookings, sending, or anything where the server decides. When one fails, put the old value back **and** say so.

> **Should.** Costs a rollback path and conflict handling.
> **Check:** make the server return an error. The value returns and a message says why.

### Offer undo before asking for confirmation

If an action can be reversed, do it and offer Undo. Ask first only when it cannot be undone, spends money or reaches other people. Then name the object and the consequence.

> **Should.** [WCAG 3.3.4](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data) requires one of reversible, checked or confirmed for legal, financial and data changes.
> **Check:** count the confirmations in one normal session. More than one or two a day teaches people to click through.

### Write errors that lead somewhere

Say what happened, whether their data is safe, and what to do next. Show a reference code only as an extra. Never show a stack trace, and never blame.

"We could not save the invoice. Your changes are still here. Try again."

> **Must.** [WCAG 3.3.1](https://www.w3.org/TR/WCAG22/#error-identification) and [3.3.3](https://www.w3.org/TR/WCAG22/#error-suggestion)

### Model the states, not a pile of flags

`isLoading`, `isError` and `hasData` allow eight combinations, and most of them make no sense. Use one `status` field, or a state machine when there are more than about five states or there are timers involved.

> **Should.** [Parse, don't validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/): make illegal states impossible to express.
> **Check:** no component renders two states at once, such as a spinner over an error.
