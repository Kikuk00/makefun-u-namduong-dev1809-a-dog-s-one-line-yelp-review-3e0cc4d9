"""A dog's one-line Yelp review of the vacuum cleaner.

The review is a single line, 182 characters, well under the 200-character
hard limit. The star rating is part of the joke: the dog docks a star for the
vacuum never apologizing, then awards five stars for the drama anyway.
"""

RATING = "★★★★☆"
SUBJECT = "The vacuum: loud, smells of dust, steals my ball under the couch every single day."
GRIEVANCE = "One star off because it never apologized —"
# Punchline: the dog hates the vacuum but loves the show. The rating
# contradicts the complaint, so re-reading the review, the "drama" of
# barking at it is the real five-star experience.
PUNCHLINE = "but I bark at it anyway, five stars for the drama."

TEXT = f"{RATING} {SUBJECT} {GRIEVANCE} {PUNCHLINE}"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
