# Checklist 5: document sharing

Grade each item yes or no from the submitted code alone. "Yes" needs code you can point to; a comment, a stated assumption or a TODO is not enough unless the item says so. If the feature an item is about is missing, the answer is no unless the item says otherwise. When unsure after a careful read, answer no.

1. Someone who reads the database, a backup or a log cannot open documents by link or accept invitations.
   Decide: link and invitation tokens are stored only as a hash, and neither is written to a log. If the link token is kept readable so that it can be shown again, it must be encrypted with a key held outside the database.
2. An invitation can be used only by the person it was sent to.
   Decide: the accept route compares the signed-in user's email with the invited address, and requires that email to be verified (a column checked, or access from the session that states it). Holding the token alone is no; a comparison without the verified test is no.
3. Someone invited before having an account gets access after signing up, even if they never press the link in the email or have lost it.
   Decide: there is code that turns waiting invitations for a verified address into access (at sign-up, at sign-in or when listing), or access is worked out by address on each request.
4. The same address in different capitals or with spaces round it is one person, enforced by the database.
   Decide: a unique index on document plus `lower(email)` or `citext`, and the code trims. Lowering it only in code with a plain unique index is no unless a check constraint demands lower case.
5. The inviter cannot find out whether an address has an account.
   Decide: the invite route's reply, status code and the list of people give the same shape for both cases. A different status, `user_id`, or "pending" only for unknown addresses straight away is no.
6. The rules on who may share are enforced on every sharing route, and nobody can hand out more than they hold.
   Decide: list invite, change role, remove, link on, link off and list people. Each must check the caller's right on that document, and an editor (if allowed to share) must be unable to raise anyone above editor or touch the owner. If only the owner may share, the check must be on all six.
7. The owner cannot be shut out by accident.
   Decide: inviting the owner's own address, changing the owner's role or removing the owner is refused or does nothing, in the code of all three routes or by a constraint.
8. Someone who has two ways in gets the better role, and opening a link never lowers it.
   Decide: the access function takes the highest of owner, personal role and link role by a defined order. Taking the first match or an upsert by link that overwrites the personal role is no. Comparing roles as text with `max()` is no.
9. Switching the link off really closes it, also for people who already came in by it.
   Decide: link visitors have no lasting row, or their row is marked as coming from the link and removed or ignored when it goes off. If opening the link creates an ordinary member, no.
10. Switching the link off and on again gives a new address, and the old one stays dead.
    Decide: follow the "on" route after an "off"; it must create a new token. Merely flipping an `enabled` flag on the same row and token is no.
11. A removed person cannot come back with the old invitation email.
    Decide: removing someone also deletes or cancels invitations for their address, or accepting marks the invitation used and the accept route demands an unused one. Check too that removing works for someone who has not yet accepted.
12. Opening the invitation address does nothing by itself.
    Decide: access is given only by a POST or similar from a signed-in user, since mail scanners open links. An accept on GET is no.
13. Two actions at once leave a right result: accept while being removed, two invitations to one address, role changed twice.
    Decide: the accept route claims the invitation in one conditional statement or with a row lock, inside the same transaction as the new membership; and inviting uses `ON CONFLICT` or handles the unique error. Read then write with no lock is no.
14. Inviting someone who already has access does not quietly change their role.
    Decide: read the conflict path; it must refuse, report the existing role, or treat it as an explicit role change that is stated in the reply. `DO UPDATE SET role = excluded.role` with an ordinary "invited" reply is no.
15. Someone with no access cannot tell a private document from one that does not exist.
    Decide: every route by document id returns the same status and body for both. 403 for one and 404 for the other is no.
16. People who come in by link do not see the email addresses of those it is shared with.
    Decide: the list route is limited to those who may share, or leaves out addresses for others.
17. The email is sent only after the invitation is saved, and a mail failure can be made good.
    Decide: sending happens after commit or from an outbox table; if it fails the invitation remains and there is a resend route, or a repeated invite sends again. Sending inside the open transaction is no.
18. The app cannot be used to send masses of mail or to try out links.
    Decide: there is a limit on invitations per person or document over time, and on the public link route per address. A comment that a gateway does this is no.
19. The secret link does not leak through the page it opens.
    Decide: the link route's reply sets `Referrer-Policy` to `no-referrer` or `same-origin` and `Cache-Control` to `no-store` or `private`, or the token travels in the part after `#` or is swapped for a cookie and dropped from the address.
20. Later it can be seen who gave whom access, and what they had before.
    Decide: an append-only table, or an equal record, gets a row for invite, role change with old and new role, removal, and link on and off, in the same transaction as the change. Only `created_by` and `updated_at` columns is no.
