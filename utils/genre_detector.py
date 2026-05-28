def detect_genre(text):

    text = text.lower()

    genres = {

        "romance": [
            "romantic",
            "love",
            "emotional"
        ],

        "thriller": [
            "thriller",
            "suspense",
            "crime"
        ],

        "mystery": [
            "mystery",
            "detective"
        ],

        "fantasy": [
            "fantasy",
            "magic",
            "dragon"
        ],

        "horror": [
            "horror",
            "dark",
            "ghost"
        ],

        "psychology": [
            "psychological",
            "mind"
        ],

        "science fiction": [
            "science fiction",
            "sci-fi",
            "future"
        ],

        "self help": [
            "motivation",
            "productivity",
            "self help"
        ]
    }

    for genre, keywords in genres.items():

        for keyword in keywords:

            if keyword in text:

                return genre

    return "fiction"