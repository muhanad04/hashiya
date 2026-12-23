# Data table

Rows people scan, compare, sort and act on.

## Choose

Use a table when people compare across rows. A list of things to open is a list. Reach for TanStack Table when you need sorting, grouping or column control, and for `role="grid"` only when cells are edited in place like a spreadsheet.

## Semantics

- `<table>` with `<caption>`, `<th scope="col">`, and `<th scope="row">` on the cell that names the row.
- Sorting is a `<button>` inside the `<th>`. `aria-sort` goes on the sorted column only.
- A table wider than its box sits in a scroll container with `role="region"`, a label and `tabindex="0"`, so the keyboard can scroll it.

## Reading

- Numbers align to the end edge with `font-variant-numeric: tabular-nums`, one unit and the same decimals. Text aligns to the start. Headers align with their column.
- Put the unit in the header, not in each cell.
- Text can be selected and copied. Do not make the whole row a click target without checking `getSelection()`, and always give the row a real link too.
- Cut-off text has a way to be read in full.

## Selection

- "Select all" says what it selected: the 25 on this page, or all 1,204 results.
- Selection is kept by row ID, never by position, so that sorting and new data do not change what is selected.
- When a filter hides selected rows, say so before a bulk action.

## Changing data

- Keep the old rows on screen while loading, slightly dimmed, instead of flashing a skeleton.
- New rows do not push what the person is reading. Offer "12 new rows".
- Page, sort and filters live in the URL.
- An empty table and a table with no matches are [different states](../interface/states.md).

## Export

- For people who use Excel, write `.xlsx`. Excel splits a CSV by the computer's own regional setting, so commas land in one column on many European machines, and `12.500` may be read as twelve thousand five hundred.
- For programs, write CSV through a library: UTF-8, ISO dates, plain numbers with a point. Cells that begin with `=`, `+`, `-` or `@` are run as formulas. Put an apostrophe before those that came from people.
- Export what the filters show, and put the date, the filters and the unit in the file name or first rows.

## Large tables

Up to a few hundred rows, load them once and filter in the browser. Beyond that, filter and page on the server, with [keyset pagination](../engineering/data.md) when the data moves. Rendering only visible rows breaks find in page and screen reader counts. If you do it, set `aria-rowcount` and `aria-rowindex`, and offer a search and an export.

## Small screens

Decide per table: keep the two or three columns that matter and open the rest, or let it scroll sideways with the naming column fixed. Do not shrink the text. If CSS turns rows into cards with `display: grid` or `block`, some browsers stop announcing a table. Put `role="table"`, `row`, `columnheader` and `cell` back.

## Accept when

- [ ] Sort by keyboard is announced, and focus stays on the header.
- [ ] Selecting, sorting, then deleting removes the rows that were selected.
- [ ] The first focused row is not hidden behind a sticky header.
- [ ] A 60-character name, a missing value and a negative number all look right.
- [ ] At 320 px every row can still be identified.

## Sources

[APG: Table](https://www.w3.org/WAI/ARIA/apg/patterns/table/) · [APG: Sortable table example](https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/sortable-table/) · [WCAG 1.4.10 Reflow](https://www.w3.org/TR/WCAG22/#reflow) · [WCAG 2.4.11 Focus not obscured](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum) · [MDN: display and tables](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display#tables) · [TanStack Table](https://tanstack.com/table/latest)
