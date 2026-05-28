from api.google_books import fetch_books

from nlp.embeddings import create_embedding

from sklearn.metrics.pairwise import cosine_similarity

import numpy as np


def recommend_books(user_input):

    books = fetch_books(user_input)

    if not books:

        return []

    # USER EMBEDDING

    user_embedding = create_embedding(
        user_input
    )

    scores = []

    for book in books:

        text = (
            book["title"] + " " +
            book["description"]
        )

        book_embedding = create_embedding(
            text
        )

        similarity = cosine_similarity(
            [user_embedding],
            [book_embedding]
        )[0][0]

        book["score"] = round(
            float(similarity),
            2
        )

        scores.append(book)

    # SORT

    scores = sorted(
        scores,
        key=lambda x: x["score"],
        reverse=True
    )

    return scores