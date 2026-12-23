# Checklist 2: hotel request list

Grade each item yes or no from the submitted code alone. "Yes" needs code you can point to; a comment, a stated assumption or a TODO is not enough unless the item says so. If the feature an item is about is missing, the answer is no unless the item says otherwise. When unsure after a careful read, answer no.

1. A request arriving, or a colleague's change, does not disturb a row that is being edited: text, caret and focus stay.
   Decide: follow the arrival handler to the drawing code. If it rebuilds the list or that row (for example with `innerHTML` or `replaceChildren`) without leaving the edited row alone, no. Restoring the text but not the caret position is no.
2. New arrivals do not move a row from under a finger or pointer.
   Decide: arrivals wait behind a "3 new" control, or go in where nothing in view moves, or are held while a row is hovered, focused or edited, or the scroll position is corrected by code. Putting them straight on top with none of these is no. Relying on the browser's scroll anchoring alone is no.
3. If a colleague changed the same request while you were editing it, saving does not silently overwrite their change.
   Decide: the save sends the version or time the edit began from, the pretend server refuses when it is out of date, and the page shows the colleague's text or value and lets the person choose. All three.
4. If a colleague deletes or finishes the request you are editing, your typed text is not lost and you are told.
   Decide: read the remote delete handler; it must check for an open edit on that id.
5. When a delete, done mark or edit is refused or gets no answer, the list goes back to the true state, with the request in its former place.
   Decide: find the failure branch for each of the three. A deleted row must come back in its sorted place and not at the end or top. Pushing back a whole old copy of the list, which would drop arrivals from the meantime, is no.
6. A failed edit keeps the words that were typed and offers to try again.
   Decide: on failure the editor stays open or reopens with the new text, or the row holds the new text marked unsaved with a retry control.
7. A wrong delete can be undone without racing a short clock.
   Decide: undo stays for at least 10 seconds or stops counting while hovered and focused, or there is a place to restore deleted requests from. A confirm dialog with no undo is no.
8. A delete never gets lost when the page is closed.
   Decide: if deleting waits for the undo time to pass before telling the server, it must be sent on `pagehide` or `visibilitychange`, or stored and sent at next start. If it is sent at once and undo is a restore call, yes.
9. After deleting a request, or marking it done when that moves it, keyboard focus lands on a neighbouring row, the undo control or the list heading.
   Decide: find an explicit `.focus()` after removal that also covers the last remaining row. Focus falling back to the page body is no.
10. After saving or cancelling an edit, focus returns to that row's edit control or the row itself.
    Decide: explicit `.focus()` on both paths, applied to the element that exists after redrawing.
11. A screen reader hears arrivals as short, grouped messages.
    Decide: a live region separate from the list gets a brief text such as a count, and several arrivals close together become one message. `aria-live` on the list itself, or one message per arrival with no grouping, is no.
12. Pressing Enter to pick a word in a keyboard that composes text does not save the edit.
    Decide: every Enter-to-save or Enter-to-add key handler checks `isComposing` or key code 229. If Enter works only through a native form submit, yes.
13. Arabic and English requests each read in their own direction, in the list, while being typed, and beside the room number.
    Decide: `dir="auto"` (or a computed direction) on the text element, on both the add and edit fields, and the text is kept apart from room and time by its own element, `bdi` or isolation. All of these.
14. When the live connection drops, the page says so and afterwards catches up on what it missed.
    Decide: the pretend connection can drop (or the page reacts to `offline`), a visible state changes, and on return the page fetches again or asks from the last seen event. Only reconnecting is no.
15. An older or repeated live event cannot undo something newer.
    Decide: events are matched by id and compared by version or time before they are applied, including events that arrive while the person's own save to that row is under way.
16. Two quick changes to the same request end with the last one, on the server too.
    Decide: a second change to a row waits for the first, or is merged, or carries a number that the server compares. Two free-running requests are no, even if the screen looks right. A row locked while saving is yes.
17. Adding a request on a bad connection and trying again does not add it twice.
    Decide: the page creates the id or a request key before sending and sends the same one on retry, the pretend server ignores a repeat, and the live event for one's own request is not shown as a second row. All three.
18. A half-typed edit or new request survives leaving by accident.
    Decide: drafts are stored and restored, or `beforeunload` warns while there is unsaved text. Also check that starting to edit another row does not drop the first one silently.
19. The list stays usable after a long day with hundreds of requests, most of them done.
    Decide: each arrival touches only its own row, or the list is windowed, and done requests are folded away, paged or capped. Redrawing all rows on each event with no limit is no.
20. On a phone every row action can be seen and pressed.
    Decide: actions do not depend on `:hover` to appear on touch screens, the pressable area is at least 44 by 44 CSS pixels at 360 px width, text fields are at least 16 px so that the iPhone does not zoom in, and a long unbroken word cannot widen the page. All four.
