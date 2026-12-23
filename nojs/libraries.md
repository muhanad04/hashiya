# Libraries before your own code

Problems that look small and are not. Use what the project already has. If it has nothing, start from this list. Every entry was checked on its registry on 23 December 2026 for a recent release and its licence. Check again before installing, and prefer the browser when [it can do it now](interface/platform.md).

## Interface

| Need | Use | Notes |
|---|---|---|
| Dialog, menu, select, tabs, tooltip in React | `@base-ui/react`, `radix-ui` or `react-aria-components` | Unstyled. React Aria is the strongest on touch, languages and right-to-left. One per project |
| The same in Svelte, Vue | `bits-ui`, `reka-ui` | |
| Styled React source you then own | `shadcn` | Updates do not arrive by themselves |
| Combobox | `downshift`, or the primitives above | Never by hand |
| Command palette | `cmdk` | |
| Positioning | CSS anchor positioning, `@floating-ui/dom` for older browsers | Position only, no keyboard or ARIA |
| Toasts in React | `sonner` | Read [toast](components/toast.md) first |
| Data table logic | `@tanstack/react-table` | |
| Thousands of rows | `@tanstack/react-virtual` | Not for fifty |
| Drag and drop | `@atlaskit/pragmatic-drag-and-drop`, `@dnd-kit/react` | You still add the keyboard way |
| Springs, gestures, layout animation | `motion` | CSS first |
| Long timelines, drawn lines, split text | `animejs` | MIT. `gsap` is as strong and free, under its own licence |
| Large or broken uploads | `uppy`, `tus-js-client` | Read [upload](components/upload.md) first |
| Calendar | `react-day-picker`, React Aria, `cally` as a web component | Read [date and time](components/date-and-time.md) first |
| Icons | `lucide` | One family |
| Charts | `@observablehq/plot`; `echarts` for dashboards; `uplot` for very many points; `d3` for a new kind | |
| 3D | `three` | |
| Rich text | `@tiptap/core`, `lexical` | `contenteditable` by hand is a trap |
| Code editor, highlighting | `codemirror`, `shiki` | |

## Data and time

| Need | Use | Notes |
|---|---|---|
| Server data in React | `@tanstack/react-query`, `swr` | Cache, retry, cancel, stale data |
| Forms in React | `react-hook-form`, `@tanstack/react-form` | |
| Validating input | `zod`, `valibot`, `ajv` for JSON Schema; `pydantic` in Python | |
| Dates and zones | `Temporal`, with `temporal-polyfill`; `date-fns` for formatting helpers | |
| Money | Integers plus currency, or `dinero.js`, `big.js` | |
| Phone numbers | `libphonenumber-js`, `phonenumbers` in Python | |
| CSV | `papaparse`; the `csv` module in Python | Never `split(',')` |
| Excel files | `write-excel-file`; `openpyxl` in Python | Better than CSV for people |
| Cleaning HTML | `dompurify`, `sanitize-html` | |
| State machines | `xstate`, `@xstate/store` | |
| Working together, offline | `yjs`, `idb` | |

## Servers and jobs

| Need | Use | Notes |
|---|---|---|
| Retries | `p-retry`; `tenacity` in Python | Read [reliability](engineering/reliability.md) |
| Limits on parallel work | `p-limit`, `p-queue` | |
| Job queue | `pg-boss` on PostgreSQL, `bullmq` on Redis | |
| SQL from TypeScript | `drizzle-orm`, `kysely`, `prisma` | |
| Migrations in Python | `alembic` | |
| Sign-in | `better-auth`, or the framework's own | |
| Passkeys, tokens | `@simplewebauthn/server`, `jose` | |
| Rate limits in Express | `express-rate-limit` | Counts per process until you give it a shared store |
| Security headers | `helmet` | |
| Logs | `pino`; `structlog` in Python | |
| Images | `sharp` | |

## Checking

| Need | Use |
|---|---|
| Browser tests | `@playwright/test` |
| Accessibility scan | `@axe-core/playwright` |
| Unit tests | `vitest`, `pytest` |
| Generated cases | `fast-check`, `hypothesis` |
| Fake network | `msw` |
| Real database in tests | `testcontainers`, or `@electric-sql/pglite` where Docker is not available |
| Known problems in packages | OSV-Scanner |
| Leaked secrets | Gitleaks |

**Avoid for new work:** `moment` (in maintenance mode), `@base-ui-components/react` (renamed to `@base-ui/react`), `bottleneck` (last release 2019), `request`, `node-sass`, `enzyme`.
