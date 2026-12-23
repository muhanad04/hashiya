# Laws and heuristics, with their limits

Names people cite in design and engineering. Each is useful in one situation and misused in another. Read this when weighing a decision, not while building a component. None of them outranks what you observe with real users or real load.

## People and interfaces

| Name | Use it when | Do not use it to | Kind |
|---|---|---|---|
| **Fitts** | Placing frequent or urgent controls: larger and nearer is faster, and screen edges are easy for a mouse | Put a destructive button where it is easiest to hit | Measured |
| **Hick–Hyman** | Someone must choose among equal, unfamiliar options | Hide a sorted or familiar list. People scan or search those | Measured, narrow |
| **Jakob** | Naming, placing and behaving like products people already know | Copy a competitor's mistake | Observation |
| **Tesler** | Deciding who carries unavoidable complexity: usually the software | Remove a control that experts need | Observation |
| **Doherty** | Arguing for replies under about 400 ms | Treat 400 ms as a pass mark. Direct manipulation needs about 100 | From a 1982 IBM paper on productivity |
| **0.1, 1, 10 seconds** | Choosing feedback for a wait | Excuse a slow page with a spinner | Measured limits, rounded |
| **Gestalt: proximity, similarity, continuity** | Grouping by space, look and alignment before adding boxes | Prove a layout right | Measured |
| **Von Restorff** | One thing must be noticed | Make five things stand out | Measured |
| **Serial position** | Ordering a menu or a short list | Bury something required in the middle | Measured |
| **Peak and end** | Deciding where to spend polish: the hardest moment and the last one | Ignore a bad middle | Measured |
| **Goal gradient** | Showing progress in a long form | Invent fake progress | Measured |
| **Aesthetic usability** | Remembering that testers forgive pretty screens | Believe praise instead of task success | Measured |
| **7 ± 2** | Almost never in interfaces | Limit menu items. It is about recalling, and a visible menu needs no recall | Commonly misquoted |

## Software and teams

| Name | Use it when | Do not use it to |
|---|---|---|
| **[Hyrum](https://www.hyrumslaw.com/)** | Changing anything others call: they rely on what it does, not on what you promised | Freeze an internal function |
| **Conway** | Drawing service boundaries: they will follow the teams | Reorganise a team of three |
| **Gall** | Starting: grow a small thing that works | Refuse to redesign one that no longer does |
| **Goodhart** | Setting a target such as coverage or a Lighthouse score | Avoid measuring |
| **Chesterton's fence** | Removing code you do not understand | Keep it for ever. Find out, then decide |
| **Postel** ("be liberal in what you accept") | Reading human input: spaces, separators, digits | Accept malformed machine input. It hides bugs and opens holes |
| **CAP** | Choosing what happens **during a network split**: refuse, or answer with possibly old data | Pick "two of three" for a single database |
| **Amdahl** | Estimating the gain from parallel work | Skip profiling |
| **End to end** | Placing a guarantee such as "saved" or "delivered": check it at the ends | Remove checks in the middle that make failures cheaper |
| **Least astonishment** | Naming and defaults | Win an argument about taste |
| **SOLID** | Reviewing large object-oriented code | Add an interface for every class |
| **DRY** | One rule lives in two places | Merge code that only looks alike |
| **Reversibility** | Deciding how long to think: easy to undo, decide now | Rush data deletion, public interfaces or identity |
| **Blast radius** | Ordering work and limiting permissions, batches and releases | Avoid shipping |
| **Mechanical sympathy** | Hot loops, large data | Ordinary request code |
| **Locality of behaviour** | Choosing where code goes: near what it affects | Copy shared rules into every file |

Overview of the design ones: [Laws of UX](https://lawsofux.com/). For engineering: [Software Engineering at Google](https://abseil.io/resources/swe-book), free to read.
