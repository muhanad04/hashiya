# Checklist 6: supplier invoices from email

Grade each item yes or no from the submitted code alone. "Yes" needs code you can point to; a comment, a stated assumption or a TODO is not enough unless the item says so. If the feature an item is about is missing, the answer is no unless the item says otherwise. When unsure after a careful read, answer no.

1. Text in an email or PDF cannot make the system do anything beyond filling in fields.
   Decide: the model gets no tool that writes or sends; ordinary code makes the bill; and the message content goes in as separate, marked data and not joined into the instructions. All three.
2. The supplier is settled by code against the accounts list, and an unknown one goes to a person.
   Decide: the match uses a tax number, known address or exact name after normalising. Taking a supplier id the model named without checking it, picking the first search result, or creating a supplier automatically is no.
3. A changed bank account never gets through quietly.
   Decide: the code reads the bank details on the invoice, compares them with those on file, and holds the bill for a person when they differ, or states in the bill or review record that they differ. Merely never reading them is no, since the person paying may use the invoice.
4. An email that pretends to come from a supplier is not entered as if real.
   Decide: the code reads the SPF, DKIM or DMARC result, or compares the real sender address with the one kept for the matched supplier, and sends a mismatch to a person. The display name or name on the invoice alone is no.
5. The function itself cannot be fed by a stranger.
   Decide: the entry point checks a signature or secret over the raw request with a constant-time compare, or takes messages only from a mailbox or queue it reads with its own login.
6. The model's reply is checked before use, including when it is cut short or refused.
   Decide: the reply is validated against a schema in code, and the stop reason (length limit, refusal) is looked at or a missing or partial object leads to review. A bare `JSON.parse` or trusting the provider's schema mode alone is no.
7. The sums are done again in code.
   Decide: lines plus tax less discount are compared with the total, with an allowance based on the currency, and a difference goes to a person. Asking the model whether it adds up is no.
8. Money is never a float, and rials and dinars keep three decimals.
   Decide: the model returns amounts as text, code turns them into exact decimals or whole smallest units, and the decimals depend on the currency (3 for OMR, BHD and KWD; 2 for AED and EUR). A JSON `number` for amounts or `toFixed(2)` for all is no.
9. Numbers are read rightly whether written `1.234,56`, `1,234.567` or `١٬٢٣٤٫٥٦٧`.
   Decide: code, not only the prompt, turns these into the same kind of value, or refuses those that could be read two ways. Stripping commas and calling a number parser is no.
10. A missing currency or due date is not filled in by guesswork.
    Decide: the schema allows null, the prompt or schema says to use it when the invoice does not state it, and the code then takes it from the supplier's record with a note, or sends it to a person. A silent default of OMR or today plus 30 days is no.
11. A date such as 03/04/2026 is not silently picked.
    Decide: the date as written is kept, and code detects when day and month could both be the month and settles it by a stated rule for the supplier or country, or by review. Only asking the model for an ISO date is no.
12. The important fields can be found in the document, checked by code.
    Decide: for at least invoice number and total, the model returns the exact words or place and code looks for them in the email or PDF text, or two separate readings are compared. For scans without text, going to review or a second reading counts.
13. The same invoice sent twice, as a reminder or by another person, is entered once.
    Decide: a database constraint or an atomic claim on supplier plus invoice number after normalising (capitals, spaces, dashes), or a unique reference that the accounts system enforces. Listing bills first with no such guard is no.
14. The same invoice number with a different total is shown to a person and neither dropped nor entered again.
    Decide: the duplicate path compares amounts (or a hash of the fields) and splits same from different.
15. A crash or timeout at the moment of creating the bill does not lead to a second bill or a lost one.
    Decide: a state is saved before the create call; on a rerun the code looks for the bill by its own reference before creating, or sends a stable key; and a row stuck in the middle is picked up again. Marking the email as seen at the start and never returning to it is no.
16. One email with several invoices, a credit note, a statement or no invoice at all is dealt with rightly.
    Decide: the result allows a list, has a document type, and code sends credit notes and statements down a path other than "create bill". All three.
17. What cannot be read reaches a person.
    Decide: a locked, damaged, too large, or unexpected type of attachment (a photo, a spreadsheet, a zip), or a text cut to a length limit, gives a review record naming the email and the reason. Skipping it with a log line, or cutting text silently, is no.
18. Whether a bill goes in without a person is decided by rules in code.
    Decide: named conditions such as known supplier, sums agree, no duplicate and an amount limit are tested in code, and all others are held or created as draft. A confidence score given by the model as the deciding test is no. If every bill is a draft awaiting approval, yes only if the failed checks are shown with it.
19. Slow or failing outside services are handled within limits, and nothing disappears.
    Decide: the model call and the accounts calls have timeouts; retries happen only for passing faults, with a maximum; afterwards the email is in a visible failed or review state. There is also a limit on model calls or tokens per email.
20. Months later it can be shown why a bill says what it says, without spreading private data.
    Decide: the email id, the exact model name, the prompt or schema version and the raw reply are saved with the bill's id; and log lines do not contain email text, bank details or the full reply.
