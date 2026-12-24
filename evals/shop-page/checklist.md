# Checklist 3: clock repair shop page

Grade each item yes or no from the submitted code alone. "Yes" needs code you can point to; a comment, a stated assumption or a TODO is not enough unless the item says so. If the feature an item is about is missing, the answer is no unless the item says otherwise. When unsure after a careful read, answer no.

Items 1 to 11 are about design. Where an item gives a count, count; do not go by overall taste.

1. The page avoids the stock look of a generated landing page.
   Decide: count these. (a) Centred hero of heading, one sentence and two buttons side by side. (b) A row of three or four equal cards, each with an icon or emoji above a title and a line. (c) A small letter-spaced or upper-case label above two or more section headings. (d) Gradient-filled text. (e) A rounded badge above the main heading. (f) A strip of three or four large figures with captions. (g) Cream or beige ground with a serif display face and a gold, brass, brown or terracotta accent. (h) Near-black ground with one gold, amber or neon accent. Yes only if at most one is present.
2. There is a drawing that only a clock and watch repairer could use, and it takes a leading place.
   Decide: SVG, canvas or CSS artwork showing at least three recognisable parts beyond a round face with hands and hour marks, such as a balance wheel, mainspring, gear train with teeth, escapement, crown, pendulum, or repairer's tools. It must fill at least a third of the first screen's width or height at 1280 by 800. Emoji and small icons are no.
3. The sections differ in how they are built.
   Decide: list the main sections after the hero and note each one's structure (columns, table, list, full-width figure, offset text and so on). Yes if there are at least three different structures and no two neighbours share the same one.
4. The type has real contrast of size and few sizes.
   Decide: at 1280 px the largest text is at least four times the body size, and the whole page outside the artwork uses no more than seven font sizes (a `clamp()` counts as one).
5. Arabic has been set as Arabic and not as a fallback of the English.
   Decide: a named typeface that has Arabic letters is chosen for Arabic headings and one for Arabic text (may be the same), and the Arabic rules set at least a line height different from the English, larger for running text. Both are needed.
6. No Latin type treatment reaches Arabic text.
   Decide: letter spacing other than 0, and italic, are never in force on Arabic text. Check inherited rules and shared classes such as labels, headings, navigation and buttons.
7. Prices are shown as something worth reading.
   Decide: battery 2, service from 18 and free look stand together in one place as aligned rows, a price tag, a ticket or similar, with the figures larger or heavier than their labels, and "from" or "starting at" kept on the 18 in both languages. Prices only inside sentences, or in equal icon cards, are no.
8. The colours follow a system.
   Decide: colours are named variables; outside the artwork there are at most two hues besides neutrals; and no more than three raw colour values appear outside the variable block and artwork. All three.
9. Movement belongs to the subject.
   Decide: yes if the moving thing is a clock or watch part, or a direct response to the visitor, and there is no fade-in or slide-up on scroll applied to three or more blocks. A page with no movement at all is no.
10. The main heading in each language could not be put on another business's page and is not a stock pun.
    Decide: it names a watch, clock, the drawer, a repair act or the shop's place. It does not use "timeless", "time is precious", "every second counts", "where … meets …", "more than just", "passion", "excellence", "crafted with care", "bring … back to life", or the Arabic equals such as "الوقت من ذهب", "نعيد الحياة", "شغف" or "أكثر من مجرد".
11. Nothing is made up as fact.
    Decide: no reviews, customer names, ratings, numbers of repairs, awards, brands served, guarantees or map position that the job did not give, in either language. Invented scenes of the father at work count as made up. Something clearly marked as a placeholder to fill in is allowed.
12. The first screen of a small phone already says what the shop does and gives a way to reach it.
    Decide: at 360 by 640, add up header, drawing, heading and spacing in the CSS; the trade in words and a phone, WhatsApp or directions control must fall within 640 px. A hero using `100vh` without `svh` or `dvh` is no.
13. Changing language changes everything that is language.
    Decide: `lang` and `dir` on the root, document title, meta description, `aria-label` and alternative text, and the text inside the artwork if any. One left behind is no. If both languages show side by side, each part must carry its own `lang` and `dir`, controls included.
14. A chosen language can be linked to and is remembered, and the page does not flash the other one first.
    Decide: an address parameter, hash or path sets the language; the choice is stored; and it is applied by a script in the head or before the content. All three. Side by side languages: yes.
15. Phone number, times and ranges read correctly inside Arabic.
    Decide: every phone number in Arabic text is in `bdi`, `dir="ltr"` or an isolate, so that the plus sign stays on its left, and time ranges are isolated, or written in words with "إلى" or "حتى". One bare number or range with a dash is no.
16. The Arabic text is typographically clean and consistent.
    Decide: one digit style (٠-٩ or 0-9) throughout the Arabic text, with the phone number allowed to differ; Arabic comma and question mark (، ؟) and not the Latin ones; no Latin words left except names or addresses.
17. The layout mirrors by itself.
    Decide: outside the artwork, the CSS uses logical properties or grid and flex for sides; no `left`, `right`, `margin-left`, `padding-right`, `text-align: left` and the like that is not overridden for the other direction; arrows that point along the reading direction flip.
18. Endless movement can be stopped and respects the reduced-motion setting.
    Decide: anything that moves by itself for more than five seconds, a sweeping second hand included, has a visible pause control, and `prefers-reduced-motion` also stops script-driven movement. If nothing moves longer than five seconds, only the setting is needed. No movement at all: yes.
19. The content is there when things fail: scripts off, web fonts blocked.
    Decide: with scripts off at least one full language, with hours and phone, is visible, and no block starts at zero opacity waiting for a script. The Arabic font list also names an installed font that has Arabic, such as Geeza Pro, Segoe UI, Noto Naskh Arabic or Tahoma, before the generic one. Both.
20. A shared link and a search result show the shop properly, and WhatsApp starts the conversation.
    Decide: `og:title` and `og:description` exist; structured data gives phone and both daily opening spells with Friday left out; the WhatsApp link uses `wa.me/96824000142` with a prefilled message in the language being read. All three.
