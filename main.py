#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse -- make.fun entry.

Writes one funny line (1-140 chars) to /output/entry.txt: the phone's own
excuse for dying at 1% battery. Stdlib only, deterministic, no network.

Judge criteria (from the kit's published brief, most important first):
  1. A funny excuse for a phone dying at 1%, in the phone's own voice.
  2. Biggest laugh: fresh, surprising, lands on first read (no stock pun).
  3. Sounds like the phone itself: bargaining, blaming, or dramatic.
  4. Tight: every word pulls weight, punch lands at the end.
  5. Natural, idiomatic English, clean spelling and punctuation.

Candidate bank, scored 1-5 against criteria 1-5 above (sum /25):
  a. "I warned you at 20%, 10%, and 5%. At 1%, I'm not dying -- I'm
     finally being listened to. Goodbye."            5+3+4+3+5 = 20
     Escalation is good; the middle clause explains the joke to death.
  b. "I'm at 1% because you used me as a flashlight, hotspot, and
     therapist. Even I need a day off."               5+3+4+4+5 = 21
     Relatable list, but "day off" is a worn closer.
  c. "Tell my charger I loved him. Tell your 47 open tabs they
     did this."                                       4+4+4+5+5 = 22
     Tight and specific; 1% itself is only implied, not stated.
  d. "This isn't death, it's a software update called 'plug me in
     or lose the group chat forever.'"                4+3+4+3+4 = 18
     Bargaining voice works; the fake-update frame is a stock bit.
  e. "I survived your ex's 2 a.m. texts; I refuse to survive your
     brightness at 100%."                             3+4+3+5+5 = 20
     Sharp, but it is a complaint about usage, not an excuse for 1%.
  f. "At 1%, I'm spending my last energy judging your screen time:
     9 hours, and somehow I'm the one dying."         5+4+4+4+5 = 22
     Strong irony; "somehow" softens the final punch.
  g. "You said 'one more video' at 20%. That was four hours ago.
     I have kept receipts -- briefly."                4+4+4+4+5 = 21
     Good callback; the receipts gag needs a beat too many.
  h. "My last wish: tell Wi-Fi I tried, tell Bluetooth it was never
     me, and tell you -- the cable was in your bag."  4+4+5+3+5 = 21
     Dramatic deathbed voice; three clauses crowd one line.
  i. "I'm not dying, I'm entering permanent low-power mode because
     someone thinks chargers grow on sofas."          5+3+4+3+5 = 20
     On-brief, but "low-power mode" phrasing is predictable.
  j. "You ignored my warnings at 20%, 10%, and 5%, so at 1% this is
     my resignation letter. It self-destructs in five seconds."
                                                       5+5+5+5+5 = 25
     Winner: the ignored-warning escalation every owner recognises,
     recast as a workplace resignation -- fresh frame, phone blaming
     its owner (criterion 3), and the self-destruct tag turns the
     dying battery itself into the punchline at the very end.

Revisions of the winner:
  Rev 1: "You ignored three low-battery warnings, so consider this my
          resignation letter. It self-destructs in five seconds."
          -> "three low-battery warnings" is abstract; naming the exact
             percentages (20/10/5) makes it specific and instantly
             visual, and plants 1% as the next step in the countdown.
  Rev 2: "You ignored me at 20%, 10%, and 5%, so at 1% I resign.
          This message will self-destruct in five seconds."
          -> "I resign" is flat and "This message will" is padding.
             "this is my resignation letter. It self-destructs..." keeps
             the letter conceit alive and lands the punch in fewer words.
  Final: candidate (j) above, unchanged after Rev 2's tightening.

Tester verification (25 Dec 2026): ran main.py twice; both runs wrote
byte-identical output, 119 characters, inside the 1-140 gate. The line
was kept unchanged: the 20/10/5 countdown into the resignation letter
is the strongest first-read laugh in the bank, and the self-destruct
tag needs the full five seconds to land as the dying-battery punch.
"""

from pathlib import Path

ENTRY = (
    "You ignored my warnings at 20%, 10%, and 5%, so at 1% this is "
    "my resignation letter. It self-destructs in five seconds."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"gate: {len(text)} chars, need 1-140"
    assert text, "gate: entry must not be only white space"
    # One clean spoken line: no double spaces or embedded newline.
    assert "\n" not in text and text == " ".join(text.split())
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
