def clean_query(text):

    text = text.lower()

    remove_words = [
        "i want",
        "i like",
        "books",
        "book",
        "also",
        "please",
        "give",
        "recommend",
        "me"
    ]

    for word in remove_words:

        text = text.replace(word, "")

    return text.strip()