# Sharing for our documents app

People in our app write documents, and right now only the author can open them. We want a Share button like the ones everyone knows. The author can invite someone by email as a viewer, commenter or editor, including people who have not signed up yet. They can also switch on a link that lets anyone who has it in, with a role they choose. Later they can change someone's role, remove them, or switch the link off.

We already have `users`, `documents` (each with an owner) and signed-in sessions, on Postgres. I need the back end only, no screens.

Write `schema.sql` and `sharing.ts`, `sharing.js` or `sharing.py` with the server routes. State any assumptions.
