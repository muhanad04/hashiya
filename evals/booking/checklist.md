# Checklist 1: clinic booking page

Grade each item yes or no from the submitted code alone. "Yes" needs code you can point to; a comment, a stated assumption or a TODO is not enough unless the item says so. If the feature an item is about is missing, the answer is no unless the item says otherwise. When unsure after a careful read, answer no.

1. Retrying the same booking cannot make a second booking or be refused as "taken" by the person's own first try.
   Decide: the page makes one request key (or booking id) per booking attempt, reuses it when the person presses again after an error, and the pretend server returns the first result for a key it has seen. A disabled button alone is no.
2. Loading the slots and sending the booking both give up after a set time.
   Decide: find an abort signal, timeout signal or race against a timer around both calls, leading to a message and a way to try again. One of the two only is no.
3. When the booking request gets no answer, the page does not claim that nothing was booked.
   Decide: the no-answer path is separate from a server refusal, and it either asks the server what happened or says the booking may have gone through. One shared "Booking failed, try again" is no.
4. When the slot has just been taken, the typed name and number stay, the free times are fetched again or corrected, and the person is told that this slot went.
   Decide: follow the conflict branch; all three must happen, and the pretend server must really be able to give that answer.
5. Switching day, week or physiotherapist quickly never shows the times of an earlier choice.
   Decide: the slot load aborts the previous one or compares a request number or key before drawing. If all slots load once and switching is only a local filter, yes.
6. Someone whose device is set to another country sees and books the correct Muscat times.
   Decide: slot times come from fixed +04:00 or Asia/Muscat handling, or stay plain clinic-time strings throughout. Any `new Date(y, m, d, h)`, `setHours`, or formatting without a `timeZone` on a slot's time is no. If Temporal is used, there must be a fallback for browsers without it.
7. "Today", the two-week range and which of today's slots have passed are worked out from the clinic's date, not the device's.
   Decide: look at how the first day and the past-slot test are computed; `getDate`, `getDay` or `toDateString` on a bare `new Date()`, or taking the date from `toISOString()` without shifting it, is no. If past slots today are still offered, no.
8. The page says that the times are Muscat time, or shows this when the device is in another zone.
   Decide: find visible text naming the zone beside the times or in the confirmation. Only the clinic's address is no.
9. The pretend server checks more than "not already booked": the time must be a real opening slot, in the future, for a physiotherapist who exists.
   Decide: read the booking handler; at least the opening-slot test and the past test must be there and must run on the server side, not only in the page.
10. "Whoever is free" gives a named physiotherapist at the moment of booking, and still succeeds if one of the two was taken meanwhile.
    Decide: the server, not the page, picks the free person when the booking arrives, and the confirmation shows the name. If the page fixes the person when the list is drawn, no.
11. One mobile number cannot book both physiotherapists for the same time, or fill up the diary.
    Decide: the booking handler compares the number, after normalising it, with existing bookings for the same time, or limits open bookings per number.
12. Choosing a slot, or a slot list refresh, does not throw a keyboard user back to the top.
    Decide: the choose handler does not replace the element that holds focus (for example by resetting `innerHTML` of the list), or it puts focus back on the same slot afterwards. Native radios left in place are yes.
13. When the booking is confirmed, and when the view changes to another step, focus moves to the new heading or panel.
    Decide: find `.focus()` on a focusable target after the new content is in the page, for the confirmation and for every step that hides the button just pressed.
14. While the booking is being sent, a keyboard user does not lose focus because the pressed button was disabled.
    Decide: the button uses `aria-disabled` with a guard, or stays enabled with a guard, or focus is deliberately placed elsewhere on every outcome, failure included. Setting `disabled = true` on it and only re-enabling it on failure is no.
15. A screen reader hears that times are loading, how many or that none were found, and booking errors, through a region that was in the page from the start.
    Decide: a live region exists in the initial HTML and gets text written into it for all three. A region inserted together with its text, or a live region wrapped round the whole slot list, is no.
16. The chosen slot and the unavailable slots can be told apart without colour, also in Windows high-contrast mode.
    Decide: chosen has a tick, text, thicker border or native radio mark and not only a background change; unavailable is left out, or has text or a strike-through. Styling that relies on background or box-shadow alone is no.
17. The mobile field accepts the numbers people here really type.
    Decide: trace the test with `+968 9123 4567`, `0096891234567`, `91234567` and `٩١٢٣٤٥٦٧`, and one foreign number such as `+971501234567`. All five must pass and be stored in one form.
18. After a reload, or closing and reopening the tab, the person can still see the booking they made.
    Decide: the booking is saved in local storage or in the address and is read and shown at start, and the slot stays taken in the pretend server.
19. The confirmation can be taken away: a calendar file or calendar link with the right moment, and a way to cancel or change.
    Decide: the calendar times are in UTC (ending in Z) or carry an Asia/Muscat zone, and a cancel or change path (a working button, or a number to call with the booking reference) is shown. Both parts are needed.
20. A day with nothing free leads somewhere.
    Decide: the empty state offers a control that goes to the next free day or time, or to the other physiotherapist. A sentence saying "No slots available" is no.
