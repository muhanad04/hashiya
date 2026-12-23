# Databases and records

Schema, transactions, queries, money and time. Details are PostgreSQL unless said.

### Let the database enforce the rules

`NOT NULL`, `UNIQUE`, `CHECK` and foreign keys hold for every program, every script and every race. A check in code before an insert does not stop two simultaneous inserts.

> **Must.** [PostgreSQL: Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
> **Check:** insert the same thing twice at the same moment. One fails, and the user sees a clear message.

### Put what must agree in one transaction

And keep it short. No network calls inside, since they hold locks while they wait. A rollback does not unsend an email.

> **Must.**
> **Check:** throw between the two writes. Neither remains.

### Know what your isolation level allows

PostgreSQL starts at Read Committed: two reads in one transaction can differ, and read-then-write loses updates. Choose one:

- One statement that does both: `UPDATE … SET n = n - 1 WHERE id = $1 AND n > 0`
- `SELECT … FOR UPDATE`, for a short edit of known rows
- A `version` column checked on save, when a person edits slowly
- `SERIALIZABLE`, with a retry on error `40001`

> **Must.** [PostgreSQL: Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)

### Two people editing one record

Send the version back with the save. If it has changed, say who changed it and offer both. The last save must not win silently.

> **Must** in business software.

### Change the schema while the old code still runs

1. Add the new column, allowing null, and release code that writes both.
2. Fill the old rows in batches. Until this ends, **new rows are not checked against old ones**. For a rule such as "no double booking", fill the rows that can still clash first, such as future dates, and check both places until it is done.
3. Read from the new column.
4. Add the constraint as `NOT VALID`, then `VALIDATE CONSTRAINT`.
5. Remove the old column in a later release.

Most `ALTER TABLE` forms take an exclusive lock, so set `lock_timeout` and use `CREATE INDEX CONCURRENTLY` on busy tables. Renaming a column in one step breaks every running copy of the program.

Rows that cannot be converted go in a list for a person, with the reason, and after they fix one it is checked again. Write down how to go back.

> **Must** on live systems. [PostgreSQL: ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html)
> **Check:** run the previous release against the new schema.

### Index for the questions you ask

Match the `WHERE` and then the `ORDER BY`. Column order matters. PostgreSQL does not index the referencing side of a foreign key, so add that index where you join on it or delete parents. Each index slows writes, so remove unused ones. Read the plan on real amounts of data.

> **Should.** [Use The Index, Luke](https://use-the-index-luke.com/), [PostgreSQL: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html). `EXPLAIN ANALYZE` really runs the statement.

### Look out for one query per row

A list of 50 orders that loads each customer separately makes 51 queries. Join, or load them together.

> **Must.**
> **Check:** log the queries for one page. The count does not grow with the rows.

### Page by position in the order, not by number

`WHERE (created_at, id) < ($1, $2) ORDER BY created_at DESC, id DESC LIMIT 25`. `OFFSET` reads and throws away everything before it, and repeats or skips rows when data changes. Its price is that you cannot jump to page 40. A cursor must carry the full value: `timestamptz` keeps microseconds and a JavaScript `Date` only milliseconds, so rows get skipped. Store `timestamptz(3)` or send the text.

> **Should.** [No offset](https://use-the-index-luke.com/no-offset). For small admin lists, `OFFSET` is fine.

### Money is whole numbers in the smallest unit, or exact decimals

Never floating point. Store the currency beside the amount, and take the number of decimals from the currency: OMR, KWD and BHD have 3, USD 2, JPY 0. Decide where rounding happens, once, and make the lines add up to the total.

> **Must.**
> **Check:** 0.1 + 0.2, a 5% tax on 0.333 OMR, and three equal parts of 10.000.

### Time is a moment, a date or a rule

- Something that happened: `timestamptz`, in UTC, shown in the reader's zone.
- A birthday or an invoice date: `date`, with no zone. `new Date('2026-12-23')` is midnight UTC and shows the day before in the Americas.
- A future meeting: local time **plus** zone name, such as `Asia/Muscat`, because governments change the rules.

> **Must.** `Temporal` has a type for each.

### Delete on purpose

A `deleted_at` column must then be filtered in every query, breaks unique constraints, and may not satisfy a request to erase someone's data. Use it when people need to restore. Otherwise delete, and keep an audit record.

> **Should.** Make uniqueness partial: `UNIQUE (email) WHERE deleted_at IS NULL`.

### Keep an audit trail where people are accountable

Who, what, when, and the old and new values, written in the same transaction and never edited. Leave out passwords and secrets.

> **Must** for money, permissions and records other people rely on.

### IDs

UUIDv7 sorts by creation time and keeps indexes compact, and it reveals that time. UUIDv4 reveals nothing. A number people read aloud, such as an invoice number, is a separate field with its own rules. An ID that is hard to guess is not access control.

> **Should.** [RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.html)

### Choosing a database

SQLite is enough for one server with modest writes, desktop, mobile and tests. PostgreSQL when several servers write. Add another system only for a need these cannot meet.

> **Should.** [SQLite: When to use](https://www.sqlite.org/whentouse.html)
