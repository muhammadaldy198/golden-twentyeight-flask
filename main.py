# SPDX-License-Identifier: MIT
import os

# Golden Twenty-Eight Decigram: 28g, 5.0g fragrance + 23g alcohol.
# Vanilla heaviest 0.8g, bergamot smallest 0.1g. Checkpoints 1.8/4.0/5.0.
RECIPE = (
    "Golden Twenty-Eight Decigram, a J'adore-inspired perfume "
    "for one 28g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 23g perfumer's "
    "alcohol, base first: vanilla 0.8g, musk 0.5g, cedar 0.3g, "
    "blackberry 0.2g; scale checkpoint 1.8g, reweigh if it "
    "misses. Heart next: jasmine 0.7g, rose 0.5g, "
    "lily-of-the-valley 0.3g, tuberose 0.2g, freesia 0.2g, plum "
    "0.1g, orchid 0.1g, violet 0.1g; checkpoint 4.0g. Top last: "
    "pear 0.3g, magnolia 0.2g, melon 0.2g, peach 0.1g, mandarin "
    "0.1g, bergamot 0.1g, smallest because it shouts; checkpoint "
    "5.0g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
