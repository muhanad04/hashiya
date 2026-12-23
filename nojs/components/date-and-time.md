# Date, time and slot

Picking a day, a range, or one of the times that are free.

## Choose

| The person | Use |
|---|---|
| Knows the date (birthday, expiry) | A text field, or three short ones. No calendar |
| Chooses a day near today | `<input type="date">`, or a calendar when the weekday or price per day matters |
| Books one of the free times | A list of slots as radio buttons, grouped by day. Not a time field |
| Chooses a range | One calendar for both ends, plus fields for typing |

## Build on

The native input gives the phone's own picker and works with a screen reader. Its value is always `2027-01-14`, whatever it shows. For a calendar in the page use React Aria, `react-day-picker` or `cally`. Written by hand, it owes a grid with one Tab stop, arrows for days, Page Up and Page Down for months, and Home and End for the week.

## Slots

- Show days with nothing free, marked as full. A missing day looks like a fault. Offer "Next free: Thu 14 Jan" when a week is empty.
- Say the length and the zone once, near the times: "Muscat time, 45 minutes". A person elsewhere sees their own time beside it.
- Slots go out of date while people think. Fetch again when the tab becomes visible, and before the last step.
- **The slot may be taken when they press Book.** The database decides, with a unique or exclusion [constraint](../engineering/data.md). Then say so, keep everything typed, remove that slot and show the nearest free ones.
- For a long form, hold the slot for a few minutes on the server, show until when, and release it by time rather than by trusting the browser to say goodbye.
- Show it as booked only when the server says so. Never [optimistically](../interface/states.md).

## Dates in code

- "Today" is a question about a zone. Ask it in the business's zone, not the browser's or the server's.
- Never build a day with `new Date('2027-01-14')`, which is midnight UTC, or find tomorrow by adding 24 hours. Use `Temporal.PlainDate`, or keep strings like `2027-01-14` and compare them as text. Ready code: [recipes](../interface/recipes.md).
- Weeks begin on different days, and in Oman the weekend is Friday and Saturday. See [Arabic](../interface/arabic.md).

## Words

"Thursday 14 January, 7:00 PM", with the weekday, since that is what people check. Never `01/02/2027`, which is two different days. The confirmation repeats date, time, zone, place and how to change it, and offers a calendar file.

## Accept when

- [ ] Two people press Book on one slot at the same moment. One gets it, and the other keeps what they typed and sees other times.
- [ ] With the device set to Los Angeles, the days and times shown are still right.
- [ ] Just before midnight, and in the week when clocks change, no day is missing or doubled.
- [ ] A time can be chosen and booked with the keyboard, and the choice is announced.
- [ ] A week with no free times still offers a way forward.

## Sources

[APG: Date picker dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/datepicker-dialog/) · [GOV.UK: Date input](https://design-system.service.gov.uk/components/date-input/) · [MDN: Temporal](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal)
