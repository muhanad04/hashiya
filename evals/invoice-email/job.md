# Supplier invoices from email into accounts

Suppliers email their invoices to one mailbox and Maryam types each one into our accounts system. It takes her two mornings a week. I'd like a server function that runs for every incoming email, uses an AI model to read the invoice, and enters it as a bill to pay.

We have about 90 suppliers, in Oman, the Emirates and Europe, writing in Arabic or English. Some put the invoice in the email itself, most attach a PDF. The accounts system has an API to look up suppliers and to list and create bills.

Write `ingest.ts`, `ingest.js` or `ingest.py`, and `schema.sql` if you need tables. Use any model provider, and state your assumptions.
