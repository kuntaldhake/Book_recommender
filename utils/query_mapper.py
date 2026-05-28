def map_query(text):

    text = text.lower()

    mappings = {

        "romantic": "romance love fiction",

        "romance": "romance love story",

        "emotional": "drama romance fiction",

        "thriller": "thriller mystery crime",

        "mystery": "mystery detective suspense",

        "psychological": "psychological thriller fiction",

        "fantasy": "fantasy magic adventure",

        "science fiction": "science fiction futuristic",

        "self help": "motivation productivity success",

        "horror": "horror dark supernatural"
    }

    final_query = []

    for key in mappings:

        if key in text:

            final_query.append(
                mappings[key]
            )

    if not final_query:

        final_query.append(text)

    return " ".join(final_query)