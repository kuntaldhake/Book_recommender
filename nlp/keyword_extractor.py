import re


def extract_keywords(text):

    text = text.lower()

    important_words = [

        "romance",
        "romantic",
        "fantasy",
        "thriller",
        "mystery",
        "psychological",
        "horror",
        "science fiction",
        "fiction",
        "dark",
        "emotional",
        "magic",
        "adventure",
        "crime",
        "self help",
        "motivation",
        "productivity",
        "historical",
        "drama"
    ]

    found_keywords = []

    for word in important_words:

        if word in text:

            found_keywords.append(word)

    if not found_keywords:

        words = re.findall(
            r'\b\w+\b',
            text
        )

        found_keywords = words[:3]

    return " ".join(found_keywords)