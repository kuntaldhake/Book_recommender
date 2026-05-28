from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(
    user_embedding,
    book_embeddings
):

    similarities = cosine_similarity(
        [user_embedding],
        book_embeddings
    )[0]

    return similarities