# CSS and UI craft

[Topic index](../README.md#find-a-concept)

Start with one real screen. Get the hierarchy and layout working with real content, add shared styles where repetition earns them, then add behavior and motion. Use a reference for the decision you're making, not as a reason to switch stacks.

## CSS architecture and tokens

CSS architecture is deciding which styles are shared and which belong to a component. A semantic token such as `--color-text-muted` names a role; the value can change by theme without changing why it is used. Cascade layers order groups of styles, but ordinary unlayered rules take precedence over ordinary layered ones.

**Agent:** Inspect the host's existing tokens and cascade before adding new ones. Implement one screen using existing roles for type, spacing, color, and focus. Promote a repeated role to a token when changes should travel together. If a rule loses unexpectedly, inspect the winning declaration before raising specificity.

- **Guide** — [MDN: Cascade layers](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Cascade_layers): how layers and unlayered styles interact; check the host's global CSS and import order.
- **Spec** — [Design Tokens Community Group: Format](https://www.designtokens.org/tr/2025.10/format/): typed tokens and aliases for interchange; plain CSS custom properties can be enough for a web project.
- **Guide** — [Tailwind CSS: Theme variables](https://tailwindcss.com/docs/theme): how existing Tailwind themes connect tokens to utilities; not a reason to migrate a project that already has a styling system.

## Intrinsic layouts

Intrinsic layouts respond to the space and content they have, not to a list of device sizes. A sidebar card can need a compact layout on a wide viewport because its container is narrow.

**Agent:** Start with normal flow, then use grid or flex for genuine layout relationships. Add a container query only if a component must change structure in different placements. Test one component in a narrow and wide container with long strings, zoom, and mixed-direction text where relevant.

- **Guide** — [Every Layout](https://every-layout.dev/): reusable recipes for spacing and composition; choose the smallest pattern that solves the problem.
- **Guide** — [MDN: CSS container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries): queries based on a containing element; check compatibility for the exact feature and your baseline layout.
- **Example** — [Utopia](https://utopia.fyi/): explore fluid type and spacing scales; inspect readability at the extremes rather than blindly pasting generated values.

## UI kit selection

Native HTML supplies behavior for standard controls. Headless primitives supply harder interactions without a finished visual system. Styled kits give you both defaults and conventions; source-distributed kits give you code to maintain.

**Agent:** State which behavior is actually missing before picking a kit. Try one representative component with the host's styling, framework, and rendering mode. Test keyboard operation, focus return, and accessible naming where applicable. Check peer dependencies, reuse terms, and who maintains local customizations.

- **Guide** — [Radix Primitives](https://www.radix-ui.com/primitives/docs/overview/introduction) and [React Aria](https://react-spectrum.adobe.com/react-aria/): React behavior and accessibility primitives; verify the specific component and styling interface.
- **Guide** — [Floating UI](https://floating-ui.com/docs/getting-started): anchor and collision-aware positioning; positioning alone does not supply accessible menu or dialog behavior.
- **Guide** — [shadcn/ui](https://ui.shadcn.com/docs): source you adopt into a project; check selected components and own the copy rather than assuming upstream changes arrive automatically.
- **Guide** — [Pico CSS](https://picocss.com/docs): semantic HTML with light styling defaults; evaluate its global rules before introducing it to a styled app.

## Motion with purpose

Motion is useful when it explains a state change, preserves orientation, or confirms an action. If users must wait for decorative movement before they can continue, the motion is getting in the way.

**Agent:** Name what the movement explains. Use CSS transitions or animations for simple state changes. Consider a library when interruption, shared layout, or timeline control is a real requirement. Test rapid toggles, keyboard use, and reduced-motion mode; the final state and feedback should remain clear even without movement.

- **Guide** — [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_transitions/Using_CSS_transitions) and [prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion): baseline browser capabilities; reduced motion should remove nonessential movement without hiding feedback.
- **Guide** — [Material Design: Motion](https://m3.material.io/styles/motion/overview): vocabulary for how movement communicates; adapt the choreography instead of importing its visual style.
- **Guide** — [Motion for React](https://motion.dev/docs/react) and [GSAP](https://gsap.com/docs/v3/): React layout and gesture animation, or imperative timelines respectively; check the runtime, bundle impact, and integration before adoption.

## Visual references without cloning

A visual reference can answer a narrow question about density, rhythm, type, or feedback. A screenshot doesn't tell you how a design works with a keyboard, at narrow widths, or when the network fails.

**Agent:** Write down the specific quality you're borrowing, then recreate that quality using the project's own structure and assets. Compare the result against the [visual hierarchy](design-and-writing.md#visual-hierarchy) and [interaction states](design-and-writing.md#interaction-states), not just against a screenshot.

- **Example** — [GOV.UK Design System: Task list](https://design-system.service.gov.uk/components/task-list/): status and hierarchy for a multi-step workflow; use only where users can reasonably complete tasks in different orders.
- **Example** — [IBM Carbon: 2x Grid](https://carbondesignsystem.com/elements/2x-grid/overview/): a concrete system for spacing and alignment; study the underlying rhythm rather than transplanting the grid.

## Inspecting and verifying CSS

A stylesheet expresses intent. The browser shows what won the cascade, how a layout resolved, and what users can actually reach. Screenshot checks and automated accessibility checks answer different questions.

**Agent:** Inspect computed styles and layout at the real entry point. Capture representative states at narrow and wide widths if visual regression matters, and manually test keyboard and reduced motion. Investigate expected versus unexpected differences before regenerating baselines.

- **Guide** — [Chrome DevTools: Inspect CSS](https://developer.chrome.com/docs/devtools/css/): trace declarations and the cascade; DevTools edits are experiments until you apply them in source.
- **Guide** — [Playwright: Visual comparisons](https://playwright.dev/docs/test-snapshots): repeatable screenshot comparisons; pin the environment and stabilize content to avoid noisy diffs.
- **Guide** — [Playwright: Accessibility testing](https://playwright.dev/docs/accessibility-testing): automate selected axe checks in reached states; a clean scan cannot establish keyboard usability or overall conformance.
