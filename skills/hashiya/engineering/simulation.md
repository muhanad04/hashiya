# Simulation, numbers and canvas

For physics, circuits, games, measuring tools, editors and anything that computes on every frame.

### Step by a fixed amount

Collect real time, run the model in equal steps, and draw between the last two results.

```js
const dt = 1 / 120; let acc = 0, last = performance.now()
function frame(now) {
  acc += Math.min((now - last) / 1000, 0.25); last = now
  while (acc >= dt) { prev = state; state = step(state, dt); acc -= dt }
  draw(prev, state, acc / dt)
  requestAnimationFrame(frame)
}
```

The limit of 0.25 s stops a slow frame from causing even more work. Steps tied to the display's rate behave differently at 60 and 144 Hz.

> **Must.** [Fix your timestep](https://gafferongames.com/post/fix_your_timestep/)
> **Check:** run at 30, 60 and 144 Hz. The same input gives the same result.

### Choose an integrator on purpose

Plain Euler gains energy, and springs explode. Semi-implicit Euler, which updates velocity and then position, is stable for most games. Runge-Kutta 4 is accurate for smooth motion. Stiff systems, such as circuits with very different time constants, need an implicit method: backward Euler or trapezoidal, from a numerical library.

> **Must.**
> **Check:** halve `dt`. If the answer changes noticeably, it was not converged. Also compare with a case you can solve by hand, and watch a quantity that should be conserved.

### Compare floating point with a tolerance

Use an absolute tolerance near zero and a relative one elsewhere: `Math.abs(a - b) <= Math.max(abs, rel * Math.max(Math.abs(a), Math.abs(b)))`. Do not subtract nearly equal numbers. Add from small to large, or use compensated summation. Decide what happens to `NaN` before it spreads.

> **Must.** [Goldberg: Floating-point arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html)

### The same input gives the same output

Seed the random generator, update in a fixed order, keep the clock out of the model. That makes replay, undo, tests and bug reports possible. Exact equality across different processors is harder, since `Math.sin` may differ, so compare with a tolerance there.

> **Should.**
> **Check:** record inputs, replay, compare the final state.

### Units are part of the value

Store SI units and convert only for display. Put the unit in the name, `delayMs`, `resistanceOhm`. Show a sensible number of digits, and never let the display round the stored value.

> **Must.**

### Separate the model from the picture

The model knows nothing about pixels or the DOM. It can then run in a test, in a worker and faster than real time.

> **Must.**

### Keep the frame

Allocate nothing per frame in the hot path. Reuse typed arrays. Draw only what changed or what is in view, and put still parts on their own layer. Move the solver to a worker when a step takes more than a few milliseconds.

> **Should.** 16.7 ms at 60 Hz, 8.3 at 120.
> **Check:** a ten-minute recording shows flat memory and no regular pauses.

### Draw sharp

Set the canvas size to CSS size times `devicePixelRatio`, scale the context, and repeat when the zoom or screen changes. Odd-width lines sit on half pixels.

> **Must.**

### Coordinates: one way in, one way out

Keep a single transform from world to screen and its inverse. Zoom around the pointer. Use the inverse for hit testing, with a tolerance in **screen** pixels so that thin things can be grabbed at any zoom.

> **Must.**

### Editors: undo is a design decision

Make each change a command or keep immutable snapshots, and group a drag into one step. Tools such as select, draw and pan are states in a state machine, and Escape always returns to a safe one.

> **Must** for anything people build in.

### Let it rest, and let people stop it

Stop asking for frames when nothing moves, when the tab is hidden and when the canvas is scrolled away (`IntersectionObserver`). Movement that starts by itself and lasts more than five seconds needs a visible Pause. Under reduced motion, begin at rest and let the person start it.

> **Must** for Pause, [WCAG 2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide). **Should** for the rest.
> **Check:** scroll it out of view. The processor is idle.

### Canvas has no accessibility of its own

What the pointer can do, the keyboard can do too, including setting an exact value and not only a push. A slider says its value with the unit, `aria-valuetext="1.25 metres"`. Provide a list or table of the same objects, keyboard control for selecting and moving, and names for controls.

> **Must** if people need it to do their work.
