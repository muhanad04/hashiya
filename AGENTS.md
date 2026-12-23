# Working on this repository

The library is `skills/hashiya/`. Everything else publishes or checks it. If you are here to **use** the conventions, read `skills/hashiya/SKILL.md` and stop.

## Commands

```sh
pip install -r tools/requirements.txt
python tools/build.py --check                            # after any change to the library
python tools/build.py && python -m http.server -d _site  # to look at the site
```

`_site/` is generated and not committed.

## Changing a rule

- One idea per `###` heading, written as an instruction. Then the text, then a quoted note with its strength (**Must**, **Should** or **Tune**), its source, and a **Check** that someone else could run.
- A number or a claim about a standard needs a primary source you have opened. If there is none, mark it **Tune**.
- Component files keep the same order: Choose, Build on, Semantics, States, Keyboard, Pointer, Motion, Edge cases, Accept when, Sources. Leave out what does not apply.
- A file stays under 1,000 words. An agent pays for each one. To add something, first look for what can go.
- New file: add a row to `SKILL.md`. The check fails without it.
- A link earns its place by settling something the text does not.
- Plain English for readers whose first language may be another one. No slogans.

Browser support in `interface/platform.md` comes from the `web-features` package. Update the date there when you check it again.

## Version

Raise the minor number in `VERSION` once per change that readers would notice.

## Pictures

`brand/` is drawn by `tools/draw_brand.py`. Change the script, not the files.
