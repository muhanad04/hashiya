# Nightly subscription charges

We sell monthly and yearly subscriptions and I still charge the cards by hand. I'd like a module that a scheduled job calls every night: it finds the subscriptions that are due, charges each saved card, and leaves our records right. When a card is declined, try again over the following days, then stop the subscription.

Some customers pay in Omani rials, some in US dollars. We use Postgres. The payment provider has a normal HTTP API for charging a saved card and looking up a charge, and it does time out sometimes. Put it behind a small client that I can swap.

Write `billing.js` or `billing.py`, plus `schema.sql` for the tables. State your assumptions.
