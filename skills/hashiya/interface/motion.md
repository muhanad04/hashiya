# Motion

When to move, for how long, and how not to get in the way.

### Give each movement a job

It shows where something came from or went, that a press was received, or that two things are connected. If you cannot name the job, remove it. The more often an action happens, the less it should animate. Keyboard actions repeated all day should not.

> **Should.** [Emil Kowalski: 7 tips](https://emilkowal.ski/ui/7-practical-animation-tips)

### Start from these times

| Movement | Duration |
|---|---|
| Press, toggle, colour change | 70 to 110 ms |
| Tooltip, menu, small fade | 100 to 150 ms |
| Accordion, dialog, toast | 150 to 250 ms |
| Drawer, page or large layout change | 250 to 400 ms |

Leaving is about a third faster than arriving. Larger distance takes a little longer. Above 300 ms, ask why.

> **Tune.** These follow [Carbon's motion tokens](https://carbondesignsystem.com/elements/motion/overview/) (70, 110, 150, 240, 400). Material's run from 50 to 1000. No standard sets them.

### Choose easing by what the thing is doing

| Thing | Curve |
|---|---|
| Arrives, or answers a press | `cubic-bezier(0, 0, 0.38, 0.9)`, fast then slow |
| Moves and stays on screen | `cubic-bezier(0.2, 0, 0.38, 0.9)` |
| Leaves for good | Ease-out and short, or an accelerating curve |
| Spins, or shows real progress | `linear` |
| Was dragged or thrown | Spring, starting with the finger's speed |

Design systems disagree about exits. Carbon and Material accelerate, and many interface engineers prefer ease-out because the first frame reacts sooner. Pick one and use it everywhere. Avoid ease-in on anything that answers a press.

> **Should.**

### Name the properties

`transition: opacity 150ms, transform 150ms`. Never `transition: all`, which also animates sizes, colours and theme changes that nobody meant.

> **Must.**
> **Check:** `rg "transition(-property)?:\s*all|transition-all"` finds nothing.

### Animate transform and opacity

They can run without layout or paint. Animating `width`, `height`, `top` or `margin` recalculates layout on every frame. For size changes use the grid row technique in [disclosure](../components/disclosure.md) or a layout animation library, and add `will-change` only after you have measured a problem.

> **Should.** [web.dev: Animations guide](https://web.dev/articles/animations-guide)

### It can be interrupted

A second press during the movement continues from the current position, or reverses. CSS transitions and springs do this. Keyframes restart from the beginning. Input is never blocked until an animation ends.

> **Must.**
> **Check:** press the toggle six times fast. There are no jumps and the final state is right.

### Reduced motion keeps the meaning

Write movement inside `@media (prefers-reduced-motion: no-preference)`, so that stillness is the default. Under reduced motion, replace slides, zooms and parallax with a short fade or an instant change. Keep feedback such as progress. Check it in JavaScript animations and in smooth scrolling too.

> **Must.** The success criterion for this, [WCAG 2.3.3](https://www.w3.org/TR/WCAG22/#animation-from-interactions), is level AAA, but the harm is real: movement makes some people ill.
> **Check:** turn it on in DevTools and repeat the main task.

### Anything that keeps moving can be stopped

Movement that starts by itself, lasts more than five seconds and sits beside other content needs a pause control. Nothing flashes more than three times in a second.

> **Must.** [WCAG 2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide), [2.3.1](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold)

### Grow from where it was opened

Set `transform-origin` to the trigger's side. Start from about 0.95 scale, not from zero. Stagger only a few items, 20 to 40 ms apart, and never make people wait for the last one.

> **Tune.**

### Moving between views

Use the View Transitions API so that a thumbnail becomes the header it opens. It works inside one page in all major browsers since October 2025, and between pages since December 2026. Without it the page simply changes, so it is safe to add.

> **Should.** [MDN: View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)

### Which tool

CSS transitions for state changes. The Web Animations API for control from script. [Motion](https://motion.dev/) for springs, gestures and layout animation in React or plain JavaScript. [GSAP](https://gsap.com/docs/v3/) for long timelines.
