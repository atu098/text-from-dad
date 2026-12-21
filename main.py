"""Text From Dad: one dad reply, written to /output/entry.txt."""

import os

# Draft notes:
# 1. The brief wants a reply, not a stand-up bit, so I kept it as a text.
# 2. First drafts leaned on the thermostat; funny, but every dad entry goes there.
# 3. The garage and porch-light versions felt like captions, not a real phone.
# 4. What finally clicked was Dad recruiting the kid into a small conspiracy.
# 5. "Your mother hid the good snacks from both of us" sets up two victims.
# 6. It also flatters the kid: Dad is treating them as a fellow adult now.
# 7. "I found them" is the whole triumph, so it gets its own short sentence.
# 8. Short sentences are how dads actually text when they think they are slick.
# 9. "This text never happened" raises the stakes without explaining the joke.
# 10. Then the pivot: no dad text ends without unsolicited maintenance advice.
# 11. Tire pressure is specific enough to sound real and useless enough to be funny.
# 12. It also implies Dad checked the car and has been waiting to mention it.
# 13. I cut a line about the driveway because it slowed the snack payoff down.
# 14. I cut an emoji for the same reason; this dad would never find the menu.
# 15. The "- Dad" sign-off is the authenticity anchor, as if the number were unknown.
# 16. Length check: the whole thing sits comfortably under the 160-character gate.
# 17. No setup from the kid is needed, so the laugh lands in a single read.
# 18. Final call: conspiracy first, car advice last, signature to seal it.

LINE = (
    "Your mother hid the good snacks from both of us. I found them. "
    "This text never happened. Also, check your tire pressure. - Dad"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
