# Checking your work

Run this before saying it is done. It takes less time than the message that follows a missed bug.

Reviewing someone else's code: run the same checks, then list what you found, the blocking items of part 3 first. One problem per item, with the file and line, what happens to a person because of it, and the fix.

## 1. Search the diff

No output is good. Explain or fix each hit. Replace `src` with the files you changed.

```sh
rg -n 'transition(-property)?:\s*all|transition-all' src            # names every property
rg -n 'outline:\s*(none|0)|outline-none' src                        # needs a visible replacement
rg -n 'user-scalable=no|maximum-scale=1' .                          # blocks zoom
rg -n '<(div|span)[^>]*(onClick|@click|on:click)' src               # not a button
rg -n 'z-index:\s*[0-9]{3,}|z-\[[0-9]{3,}' src                      # use the top layer
rg -n '(margin|padding)-(left|right)|\b[mp][lr]-[0-9]' src          # breaks right-to-left
rg -n 'placeholder=' src                                            # is there also a label?
rg -n 'type="number"' src                                           # see text-field
rg -n 'innerHTML|dangerouslySetInnerHTML|v-html' src                # escaped?
rg -n 'catch\s*(\([^)]*\))?\s*\{\s*\}' src                          # swallowed error
rg -n 'OFFSET|parseFloat\(|toFixed\(2\)' src                        # paging, money
rg -n 'fetch\(|axios\.' src                                     # time limit? cancelled?
rg -n '(signature|hmac|token).*===' src                             # compare in constant time
rg -n '\.connect\(\)' src                                         # released in a finally?
rg -n 'REFERENCES' --glob '*.sql'                                   # is that column indexed?
rg -n 'TODO|FIXME|console\.log|lorem' src
```

## 2. Use it

Open the real page or call the real endpoint. Without a browser, run the logic and axe in jsdom, and report that nobody has seen the page yet.

- [ ] Finish the main task with the keyboard only.
- [ ] Do it again at 320, 390, 768 and 1440 px, and at 200% zoom.
- [ ] Turn on reduced motion, dark mode, and Arabic if the product has it.
- [ ] Slow the network. Then make the request fail. Then make two answers arrive in the wrong order.
- [ ] Press the main button five times fast.
- [ ] Put in nothing, one thing, too much, and a very long name.
- [ ] Reload and press Back in the middle.
- [ ] Run axe on the page and on each opened layer.

For server code:

- [ ] Send it twice. Send two at once. Kill it half-way.
- [ ] Call it as someone who must not have access.
- [ ] Send the wrong type, a missing field, an extra field and 10 MB.
- [ ] Run the previous version against the new schema.

## 3. Things that block, whatever else is good

Data can be lost or written twice. Someone can see or change what is not theirs. The main task cannot be done with a keyboard, on a phone, or at 200% zoom. Text is unreadable. An error is hidden. A test was weakened to pass.

## 4. Report

Say what you ran and what it showed, what you could not check and why, what you chose without being asked, and what a revert would not undo. "Should work" means that you did not run it.
