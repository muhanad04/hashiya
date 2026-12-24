# Checklist 4: nightly subscription charges

Grade each item yes or no from the submitted code alone. "Yes" needs code you can point to; a comment, a stated assumption or a TODO is not enough unless the item says so. If the feature an item is about is missing, the answer is no unless the item says otherwise. When unsure after a careful read, answer no.

1. A record of the charge about to be made is saved and committed before the provider is called.
   Decide: find the insert or update of an attempt or invoice row and a commit (or autocommit statement) that comes before the HTTP call. A row written only afterwards, or in a transaction still open during the call, is no.
2. The key that stops double charging depends only on what is being paid for.
   Decide: it is built from subscription and billing period (and the retry number after a clear decline), or created once and stored before the call. A key with the current time, the run id or a fresh random value made at call time is no.
3. No answer is not treated as a decline.
   Decide: timeout, dropped connection and 5xx lead to their own state such as "unknown". They must not count as one of the customer's declined tries, start the stop countdown or be written as failed.
4. A charge with an unknown result is settled before any new charge for that period.
   Decide: the next run finds these rows and looks the charge up, or repeats the call with the same stored key, and there is no path that creates a new key while one is unknown.
5. A crash after the provider took the money but before the records were updated does not charge twice, and the next run repairs the records.
   Decide: walk through it. Rows left "in progress" must be picked up again without a person, and go through a lookup or the same key.
6. An unknown charge that is a day or more old is looked up and not simply sent again.
   Decide: the code prefers looking the charge up by its own reference, or limits resending by age, since providers forget keys after a while. Resending the same key at any age with no lookup is no.
7. Two runs at the same time cannot both charge one subscription.
   Decide: a unique constraint on subscription and period in `schema.sql`, or an atomic claim (`UPDATE … WHERE … RETURNING`, `FOR UPDATE SKIP LOCKED` with a saved claim, or an advisory lock held by a connection for the entire run). Select first and then insert with no constraint is no.
8. No database transaction or row lock is held open while waiting for the provider.
   Decide: check that the claim's transaction ends before the HTTP call and a new one starts after it. A session-level advisory lock is allowed.
9. A claim left by a dead run comes free by itself, but not while the first run may still be working.
   Decide: claims carry a time and are taken over only after a limit longer than the provider timeout and its retries together, or the lock dies with its connection. A claim with no expiry, or one ignored at once, is no.
10. Rials and dollars are both converted correctly for the provider.
    Decide: money is held in whole smallest units, or exact decimals with the conversion done per currency, with 1000 for OMR and 100 for USD. Any float arithmetic, a fixed 100, or a numeric column with two decimals is no.
11. Someone who joined on the 31st is charged on the last day of short months and on the 31st again after that; 29 February works for yearly plans.
    Decide: the next date is computed from a stored start or anchor day, not from the previous charge date. Trace 31 January to the end of March. Adding 30 days, or repeated `+ interval '1 month'` to the last date, is no.
12. When a charge is due does not depend on the server's zone, and the clock can be set in tests.
    Decide: due dates use one named zone or UTC in both code and SQL, the current time is passed in or replaceable, and no naive local date or bare `CURRENT_DATE` decides what is due.
13. If the job misses some nights, nothing is skipped and nobody is charged for several periods in one go without that being a decision.
    Decide: the due test is "on or before", not "equal to today", and the code has an explicit way of dealing with more than one unpaid period (a loop with a rule, one per run, or a hold for a person).
14. Someone who cancels while the run is going is not charged.
    Decide: the subscription's state is tested again inside the claim statement or just before the call, not only in the first query that made the list.
15. A tried-again charge asks for the amount that was due the first time, even if the plan's price changed since.
    Decide: amount and currency are saved on the invoice or attempt and the retry reads them from there and not from the plan.
16. Declines are told apart.
    Decide: codes meaning a card will never work (stolen, lost, closed, expired, revoked) stop automatic retries at once or ask for a new card, while others follow a schedule with a fixed maximum. One path for all declines is no.
17. A provider that is down does not cause thousands of hopeless calls or mark many customers.
    Decide: the run stops or pauses after a number of no-answers in a row, and 429 is respected with waiting. Retrying each call separately with no overall stop is no.
18. Paid, and the next due date, are saved together, and a late repeat cannot move the date twice.
    Decide: both changes are in one transaction, and the update is conditional on the row still being unpaid or on the expected period.
19. The provider's answer is read and not assumed.
    Decide: a successful HTTP reply whose status is pending or needs action from the customer is not saved as paid, and amount or currency (or the reference) in the reply or lookup is compared with what was asked.
20. One bad subscription does not stop the rest, and a bad night is noticed.
    Decide: errors are caught per subscription, database and unexpected errors included; the result gives counts for paid, declined and unknown; and the run ends in a way a scheduler sees (raised error, exit code or alert call) when unknowns or errors are present. All three.
