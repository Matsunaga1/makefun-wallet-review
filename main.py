"""A worn-out wallet reviews its owner, Yelp style."""

STARS = "★☆☆☆☆"
SCENE = "He tapped me at 2 a.m. for a $47 candle called 'Forest Rain,'"
COMPLAINT = "then asked me why rent was short."
VERDICT = "I am leather, not a loan officer. Would not be carried again. One star."


def review():
    parts = [STARS, SCENE, COMPLAINT, VERDICT]
    return " ".join(parts)


if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(review())
