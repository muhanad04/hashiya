# Testing

What to test, where, and how to know a test is worth keeping.

### Test the risk at the cheapest place that reaches it

Rules and calculations: plain unit tests. Queries, constraints and permissions: against a real database, in Testcontainers. A few journeys that would hurt the business if broken: in a real browser. If a cheaper test covers it, delete the expensive one.

> **Should.** [The practical test pyramid](https://martinfowler.com/articles/practical-test-pyramid.html). The shape is a guide, not a quota.

### Test what a user or caller can observe

Assert on output, screen, stored rows and sent messages. Tests that count internal calls break on every tidy-up and miss real faults.

> **Must.**
> **Check:** rename a private function. No test changes.

### See it fail

Before trusting a new test, break the code and watch it go red for the right reason.

> **Must.** Never weaken, skip or delete a failing test to finish. Say that it fails.

### Cover the edges people forget

None, one, many, too many. Zero, negative, very large. Missing and extra fields. Duplicates. Wrong permissions. Two at once. Arabic text, emoji, a 300-letter name. The last day of the month. A server that times out.

> **Must** for the main path of the feature.

### Generate cases for pure logic

Write the rule instead of the examples: decoding what you encoded gives the original, sorting twice equals sorting once, parts add up to the total. Hypothesis and fast-check then look for a counter-example and shrink it.

> **Should** for parsers, money, dates, merging and anything with an inverse.

### Find elements as people do

`getByRole('button', { name: 'Save' })`, not `.btn-3 > span`. Use assertions that wait, such as `await expect(locator).toBeVisible()`. Never a fixed sleep.

> **Must.** [Playwright: Best practices](https://playwright.dev/docs/best-practices)

### Control what varies

Fix the clock, the time zone, the random seed and the network. Each test makes its own data and can run alone, in any order. A test that sometimes fails is a bug: find the race, do not add retries.

> **Must.**
> **Check:** run the suite in random order, three times.

### Accessibility: automate the part that can be

Run axe on each page **and** each opened state, then do the keyboard by hand. Tools find only some of the problems.

```js
import AxeBuilder from '@axe-core/playwright'
const { violations } = await new AxeBuilder({ page }).analyze()
expect(violations).toEqual([])
```

> **Must** for the scan. A clean scan is not conformance.

### Compare pictures only when stable

One browser version, one machine type, fonts loaded, animation off, fixed data. Look at each difference before accepting a new baseline.

> **Should** for design systems and charts.

### Mock at the edge

Fake the network with Mock Service Worker, not your own functions. If the real service can change without you, add a contract test or a small scheduled check against its sandbox.

> **Should.**

### When something breaks in production

First a test that fails the same way, then the fix.

> **Must** when it can be reproduced.
