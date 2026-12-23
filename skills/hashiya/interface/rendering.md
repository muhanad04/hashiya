# Browser speed

Loading, responding and drawing. For servers and algorithms, read [performance](../engineering/performance.md).

### Know the three numbers

| Metric | Good, at the 75th percentile of real visits |
|---|---|
| Largest contentful paint | 2.5 s or less |
| Interaction to next paint | 200 ms or less. Over 500 is poor |
| Cumulative layout shift | 0.1 or less |

> **Should.** [web.dev: Vitals](https://web.dev/articles/vitals), [INP](https://web.dev/articles/inp). A Lighthouse score from one laptop is a hint, not the measurement.

### Answer first, then work

In a handler, change what the person sees, let the browser paint, then do the heavy part. Break work longer than 50 ms into pieces with `await scheduler.yield()` and a `setTimeout` fallback. Safari does not have it yet.

> **Should.** [web.dev: Optimize long tasks](https://web.dev/articles/optimize-long-tasks)
> **Check:** record the interaction with 4x CPU slowdown. The visible response comes before the long bar.

### Stay inside the frame

At 60 Hz there are 16.7 ms for everything, and at 120 Hz 8.3. The browser needs part of it. Move parsing, search and simulation of more than a few milliseconds to a Web Worker, and pass large buffers by transfer.

> **Tune.** Workers cost set-up time and copying, so small jobs are faster without.

### Do not make the browser measure repeatedly

Reading `offsetWidth` or `getBoundingClientRect()` after a write forces layout at once. In a loop that is layout thrashing. Read everything first, then write. Prefer `ResizeObserver` and `IntersectionObserver` to measuring in scroll handlers.

> **Must** in loops.

### Send less

- Images: the right size with `srcset`, AVIF or WebP, `loading="lazy"` below the first screen, and never on the largest image, which gets `fetchpriority="high"`.
- Fonts: WOFF2, subset, two or three files, preload the one used first.
- JavaScript: split by route, load editors, charts and maps when they are opened, and check what a package adds before installing it.

> **Should.**
> **Check:** the first view has no request that the first view does not use.

### Render only what can be seen

For hundreds of simple rows, `content-visibility: auto` with `contain-intrinsic-size` is enough and keeps find in page. For thousands, use TanStack Virtual, and know the cost: find in page, printing, screen reader counts and variable heights all get harder.

> **Should.** Do not virtualise fifty rows.

### Cancel what nobody is waiting for

Abort requests when the query changes or the view closes, with `AbortController`. Pause timers, animation loops and polling when `document.hidden` is true.

> **Should.** See [async code](../engineering/async.md)

### Keep hydration honest

The server and the first client render must produce the same HTML. Dates, random IDs, `window` checks and locale differences break this. Controls that look ready before their code arrives must still do something, which is another reason to use real links and forms.

> **Must** in server-rendered apps.

### Measure, change one thing, measure again

> **Must.** Keep both numbers in the pull request. If the change did not help, remove it.
