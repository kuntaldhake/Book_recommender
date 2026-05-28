import requests
from urllib.parse import quote


def fetch_books(query):

    try:

        encoded_query = quote(query)

        url = (
            "https://openlibrary.org/search.json?"
            f"title={encoded_query}"
        )

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(
            url,
            headers=headers
        )

        print("STATUS:", response.status_code)

        if response.status_code != 200:
            return []

        data = response.json()

        docs = data.get("docs", [])

        books = []

        for item in docs[:10]:

            title = item.get(
                "title",
                "N/A"
            )

            authors = item.get(
                "author_name",
                ["Unknown"]
            )

            cover_id = item.get(
                "cover_i"
            )

            thumbnail = ""

            if cover_id:

                thumbnail = (
                    "https://covers.openlibrary.org/b/id/"
                    f"{cover_id}-M.jpg"
                )

            subjects = item.get(
                "subject",
                []
            )

            description = " ".join(
                subjects[:10]
            )

            if not description:
                description = title

            books.append({
                "title": title,
                "authors": authors,
                "description": description,
                "thumbnail": thumbnail,
                "rating": "N/A"
            })

        return books

    except Exception as e:

        print("ERROR:", e)

        return []
    