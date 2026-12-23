# Security and privacy

What to check whenever code handles accounts, input or other people's data.

### Decide access on the server, per object, every time

Being signed in is not permission. Check that **this** person may do **this** to **this** record, where the record is read or changed. Refuse by default. Hidden buttons and long IDs protect nothing. In a system with several customers, put the tenant in every query, or use row-level security.

> **Must.** Broken access control is first in the [OWASP Top 10:2025](https://top10.owasp.org/2025/). [OWASP: Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
> **Check:** sign in as A, take a request, replace the ID with one of B's. Do it for read, change, delete, export and file links.

### Keep data and code apart

| Going into | Use | Never |
|---|---|---|
| SQL | Parameters | String joining, even for "safe" values |
| HTML | The framework's escaping, `textContent` | `innerHTML` with outside data |
| Rich text from users | DOMPurify, on output | Your own filter |
| Shell | An argument list, no shell | A command string |
| URLs | `new URL()`, and allow only `https:` and `mailto:` | `javascript:` links from data |
| File paths | A generated name, checked to be inside the folder | The uploaded name |
| CSV for Excel | A quote before cells that start with `=`, `+`, `-` or `@` | Raw export |

> **Must.** [OWASP: Injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html)

### Do not write your own sign-in

Use the framework's, a maintained library or a provider. Prefer passkeys. If you store passwords:

- Hash with Argon2id, at least 19 MiB of memory, 2 iterations, 1 lane.
- At least 15 characters when the password is the only factor, 8 with a second one. Allow 64 or more, every character, and paste.
- No rules about capitals and symbols, and no forced changes. Refuse common and leaked passwords.
- The same answer and the same time for a wrong name and a wrong password. Limit attempts.

> **Must.** [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html), [OWASP: Password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

### Sessions

Cookies with `HttpOnly`, `Secure` and `SameSite=Lax` or stricter. A new session ID after signing in. Sign-out ends it on the server. Do not keep tokens in `localStorage`, where any injected script can read them. Requests that change something need protection from other sites, even with `SameSite`.

> **Must.** [OWASP: Session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), [CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

### Secrets never travel

Not in the repository, the browser bundle, logs, error messages or prompts. Anything with a public prefix such as `NEXT_PUBLIC_` or `VITE_` is public. If one leaks, replace it first and clean the history second.

> **Must.**
> **Check:** run Gitleaks on the repository, and search the built files for the key's first characters.

### Fetching an address someone gave you

Your server can reach things they cannot, such as the cloud's internal metadata address. Allow a list of hosts, or resolve the name and refuse private addresses, on every redirect too.

> **Must.** [OWASP: SSRF](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)

### Uploads

Limit the size before reading it all. Check the content, not only the extension. Store outside the web root under a generated name, and serve from another domain or as a download.

> **Must.**

### Headers that are nearly free

A Content Security Policy without `unsafe-inline` scripts, HSTS, `X-Content-Type-Options: nosniff`, and `frame-ancestors`. Use Helmet or the framework's setting.

> **Should.**

### Keep less

Collect what has a use, and delete it on a schedule. Leave names, numbers, tokens and message text out of logs and analytics. Test with invented people.

> **Must.**
> **Check:** follow one phone number from the form to every place it ends up.

### Watch what you install

Lockfile committed, installs from it in CI (`npm ci`), known problems scanned with OSV-Scanner, actions pinned to a commit. Install scripts run with your permissions.

> **Must.**

### Let errors fail closed

If the permission check throws, the answer is no. Tell the user little and the log enough.

> **Must.**

For a full audit use [OWASP ASVS 5.0](https://github.com/OWASP/ASVS). Passing this page is not one.
