# Web design and UI

**Open for:** design direction, CSS architecture, interface conventions, component kits, motion, or accessibility.

[Design direction](#design-direction-and-critique) · [CSS and layout](#css-layout-and-tokens) · [UI kits](#component-kits-and-primitives) · [Motion](#motion-and-interaction) · [Accessibility](#accessibility-and-browser-checks)

**Know first:** [Visual hierarchy](../topics/design-and-writing.md#visual-hierarchy) · [Interaction states](../topics/design-and-writing.md#interaction-states) · [Tokens and cascade](../topics/css-and-ui-craft.md#css-architecture-and-tokens) · [Intrinsic layout](../topics/css-and-ui-craft.md#intrinsic-layouts) · [Native controls](../topics/web-interfaces.md#native-controls) · [Focus](../topics/web-interfaces.md#visible-focus) · [Reflow](../topics/web-interfaces.md#responsive-reflow) · [RTL](../topics/web-interfaces.md#direction-and-localization).

**Agent:** Start with the user task and inspect the host's components and tokens. Use the browser when it covers the behavior. Borrow one reference for a specific gap, not a whole visual identity. Verify the normal flow, keyboard, narrow layout, failures, and reduced motion before calling a screen done.

## Design direction and critique

| Open | Reach for it when |
| --- | --- |
| [GOV.UK Design System](https://design-system.service.gov.uk/) | Studying plain-language, accessible forms, status, and public-service patterns. |
| [IBM Carbon](https://www.carbondesignsystem.com/) | Studying enterprise layout, tokens, density, and component usage. |
| [Material 3](https://m3.material.io/) | Checking design-system conventions for color roles, type, state, and motion. |
| [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) | Designing for Apple platforms; native conventions aren't automatically web conventions. |
| [Mobbin](https://mobbin.com/) | Comparing real product flows and screen patterns; catalog access can be limited. |
| [Awwwards](https://www.awwwards.com/) | Gathering expressive editorial direction; awards don't establish usability. |
| [Page Flows](https://pageflows.com/) | Comparing the steps and transitions of complete product journeys. |
| [DESIGN.md](https://github.com/google-labs-code/design.md) | Exploring a format for design decisions that people and agents can read. |
| [Unslop](https://github.com/heydamir/unslop) | Critiquing generic AI-looking UI; study the skill as a reference before adopting it. |
| [Impeccable](https://impeccable.style/) | Reviewing AI-assisted UI for craft across type, layout, color, and interaction. |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Studying reference-led art direction and browser review for agent-built interfaces; inspect the skills before adopting them. |
| [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) | Reviewing concrete user-interface conventions; reconcile with the target project's rules. |
| [Refero Styles](https://styles.refero.design/) | Comparing visual systems and DESIGN.md examples; borrow the principle, not the brand. |
| [OpenDesign](https://open-design.ai/) | Evaluating an agent-assisted prototyping workspace; review local setup and data handling before connecting models. |

## CSS, layout, and tokens

| Open | Reach for it when |
| --- | --- |
| [web.dev Learn CSS](https://web.dev/learn/css/) | Looking up fundamentals such as sizing, flow, cascade, and logical properties. |
| [CSS Tricks: Guide to Grid](https://css-tricks.com/complete-guide-css-grid-layout/) | Reading a visual map of grid concepts; confirm current details on MDN. |
| [Every Layout](https://every-layout.dev/) | Choosing intrinsic composition patterns before multiplying breakpoints. |
| [Utopia](https://utopia.fyi/) | Exploring fluid type and spacing; test generated values at the extremes. |
| [DTCG token format](https://www.designtokens.org/tr/2025.10/format/) | Interchanging typed tokens and aliases between tools. |
| [Open Props](https://open-props.style/) | Trying CSS custom-property presets without adopting a component framework. |
| [Radix Colors](https://www.radix-ui.com/colors) | Starting from color scales with roles; verify contrast in the actual pairs. |
| [Baseline](https://web.dev/baseline) | Checking whether a new CSS or web-platform feature fits your browser policy. |

## Component kits and primitives

| Open | Reach for it when |
| --- | --- |
| [Radix Primitives](https://www.radix-ui.com/primitives/docs/overview/introduction) | You need React behavioral primitives with styling left to you. |
| [Base UI](https://base-ui.com/) | You need unstyled React components with accessible interaction primitives. |
| [React Aria](https://react-aria.adobe.com/) | You need robust React interaction behavior, including complex controls. |
| [Floating UI](https://floating-ui.com/) | You need collision-aware positioning for anchored content. |
| [Ariakit](https://ariakit.com/) | You need accessible, composable React primitives for custom controls. |
| [Bits UI](https://bits-ui.com/) | You need headless primitives in a Svelte project. |
| [Reka UI](https://reka-ui.com/) | You need headless primitives in a Vue project. |
| [shadcn/ui](https://ui.shadcn.com/docs) | You want React components distributed as source your project maintains. |
| [Pico CSS](https://picocss.com/docs) | Simple semantic markup needs styling without a component runtime. |
| [MUI](https://mui.com/material-ui/) | An existing React project benefits from a mature Material component suite. |
| [Headless UI](https://headlessui.com/) | A React or Vue project needs unstyled common controls with keyboard behavior. |
| [daisyUI](https://daisyui.com/) | A Tailwind project needs styled classes and themes; verify behavior separately. |
| [Bootstrap](https://getbootstrap.com/docs/5.3/getting-started/introduction/) | Extending a Bootstrap project without introducing a second component system. |
| [Web Awesome](https://webawesome.com/) | Evaluating framework-neutral web components; check rendering and theme integration. |
| [21st.dev](https://21st.dev/) | Browsing React and Tailwind component examples; check each contributor's terms. |
| [React Bits](https://reactbits.dev/) | Browsing animated React components and backgrounds; inspect runtime cost. |
| [Kibo UI](https://www.kibo-ui.com/) | Looking for composable shadcn-style registry extensions; review selected dependencies. |
| [Aceternity UI](https://ui.aceternity.com/) | Browsing React and Tailwind landing-page components; check the specific example's terms and reduced-motion behavior. |
| [Magic UI](https://magicui.design/) | Browsing motion-heavy landing-page components; verify nonanimated behavior. |
| [Lucide](https://lucide.dev/) | Using a consistent icon set; supply accessible names when icons carry meaning. |
| [Storybook](https://storybook.js.org/docs) | Exercising a component's states in isolation; still verify it in the real flow. |

## Motion and interaction

| Open | Reach for it when |
| --- | --- |
| [MDN: Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API) | Browser-native animation needs imperative playback control. |
| [Motion](https://motion.dev/) | UI animation needs interruption, layout transitions, or gestures beyond simple CSS. |
| [GSAP](https://gsap.com/docs/v3/) | Sequencing timeline-heavy motion; check project fit and distribution terms. |
| [Anime.js](https://animejs.com/) | Coordinating JavaScript-driven animation; try native CSS first for simple states. |
| [Motion Primitives](https://motion-primitives.com/) | Browsing React examples for layouts, text, and transitions. |
| [Motion examples](https://motion.dev/examples) | Looking up a specific React, Vue, or JavaScript animation pattern before recreating it. |
| [Tailwind CSS Animated](https://www.tailwindcss-animated.com/) | Exploring utility-based animation presets; set your own reduced-motion behavior. |
| [Animista](https://animista.net/) | Prototyping a CSS animation and inspecting the generated keyframes. |
| [Hover.css](https://ianlunn.github.io/Hover/) | Studying small CSS effects; add keyboard equivalents for meaningful feedback. |
| [LottieFiles](https://lottiefiles.com/) | Exploring vector animation assets; check each asset's rights and file cost. |
| [Rive](https://rive.app/) | Evaluating interactive vector animation with state machines and a runtime. |
| [MotionSites](https://www.motionsites.ai/) | Browsing motion-heavy website ideas; treat prompts and templates as external examples. |

Looking for **motion.so**? It is a video tool, not the Motion web animation library; find it in [Graphics and media](graphics-and-media.md#motion-graphics-and-video).

## Accessibility and browser checks

| Open | Reach for it when |
| --- | --- |
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Checking the actual accessibility success criteria and exceptions. |
| [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/) | Studying keyboard and semantics for a custom interaction pattern. |
| [W3C Internationalization](https://www.w3.org/International/) | Checking bidi, language, and localization guidance before hardcoding assumptions. |
| [axe-core](https://github.com/dequelabs/axe-core) | Checking automatable accessibility rules; add manual keyboard and zoom checks. |
| [Chrome DevTools: CSS](https://developer.chrome.com/docs/devtools/css/) | Inspecting the winning cascade, computed properties, and layout. |
| [Playwright screenshot comparisons](https://playwright.dev/docs/test-snapshots) | Comparing stable visual states in a pinned browser environment. |
