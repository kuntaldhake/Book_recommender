import streamlit as st
import base64

from recommender.recommendation_engine import recommend_books
from nlp.mood_analysis import detect_mood
from utils.genre_detector import detect_genre


# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="AI NLP Book Recommendation System",
    page_icon="📚",
    layout="wide"
)


# ---------------------------------------------------
# BACKGROUND IMAGE
# ---------------------------------------------------

def add_bg():

    try:

        with open(
            "assets/background.jpg",
            "rb"
        ) as image_file:

            encoded = base64.b64encode(
                image_file.read()
            ).decode()

        st.markdown(
            f"""
            <style>

            /* APP BACKGROUND */

            .stApp {{

                background-image: url(
                    "data:image/jpg;base64,{encoded}"
                );

                background-size: cover;

                background-position: center;

                background-attachment: fixed;
            }}

            /* DARK OVERLAY */

            .stApp::before {{

                content: "";

                position: fixed;

                top: 0;
                left: 0;

                width: 100%;
                height: 100%;

                background: linear-gradient(
                    rgba(0,0,0,0.75),
                    rgba(0,0,0,0.75)
                );

                z-index: -1;
            }}

            /* TEXT COLOR */

            h1, h2, h3, h4, h5, h6,
            p, label, div, span {{

                color: white !important;
            }}

            /* SIDEBAR */

            section[data-testid="stSidebar"] {{

                background-color: rgba(
                    0,
                    0,
                    0,
                    0.85
                );
            }}

            /* TEXT AREA */

            textarea {{

                background-color: rgba(
                    255,
                    255,
                    255,
                    0.95
                ) !important;

                color: black !important;

                border-radius: 12px !important;

                font-size: 18px !important;
            }}

            /* BUTTON */

            .stButton button {{

                background-color: #ff4b4b;

                color: white;

                border-radius: 12px;

                border: none;

                padding: 12px 24px;

                font-size: 18px;

                font-weight: bold;
            }}

            .stButton button:hover {{

                background-color: #ff2e2e;

                color: white;
            }}

            </style>
            """,
            unsafe_allow_html=True
        )

    except:
        pass


# APPLY BACKGROUND
add_bg()


# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.markdown(
    "## 🎯 Explore Genres"
)

genre = st.sidebar.radio(
    "Choose Genre",
    [
        "Fantasy",
        "Romance",
        "Thriller",
        "Psychology",
        "Self Help",
        "Mystery",
        "Science Fiction",
        "Horror"
    ]
)


# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.markdown(
    """
    <h1 style='
        text-align: center;
        font-size: 42px;
        margin-top: 10px;
        color: white;
    '>

    📚 AI-Powered NLP Book Recommendation System

    </h1>

    <p style='
        text-align: center;
        font-size: 18px;
        color: white;
        margin-bottom: 35px;
    '>

    Discover books using NLP,
    transformer embeddings,
    and semantic similarity.

    </p>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------
# USER INPUT
# ---------------------------------------------------

query = st.text_area(
    "Describe what kind of books you like",
    placeholder=(
        "Example: emotional romantic fantasy books"
    )
)


# ---------------------------------------------------
# BUTTON
# ---------------------------------------------------

if st.button("🔍 Recommend Books"):

    if len(query.strip()) < 3:

        st.warning(
            "Please enter valid preferences."
        )

    else:

        # DETECT MOOD
        mood = detect_mood(query)

        # DETECT GENRE
        detected_genre = detect_genre(query)

        # FINAL QUERY
        final_query = (
            detected_genre + " " +
            mood + " " +
            genre
        )

        # LOADING
        with st.spinner(
            "Finding perfect books for you..."
        ):

            books = recommend_books(
                final_query
            )

        # NO BOOKS
        if not books:

            st.error(
                "No books found."
            )

        else:

            st.success(
                f"{len(books)} books recommended for you!"
            )

            st.write("")

            # DISPLAY BOOKS

            for book in books:

                with st.container(border=True):

                    col1, col2 = st.columns(
                        [1, 3]
                    )

                    # BOOK IMAGE

                    with col1:

                        if book["thumbnail"]:

                            st.image(
                                book["thumbnail"],
                                width=150
                            )

                    # BOOK DETAILS

                    with col2:

                        st.markdown(
                            f"""
                            ### 📖 {book['title']}
                            """
                        )

                        st.write(
                            "✍ Authors:",
                            ", ".join(
                                book["authors"]
                            )
                        )

                        st.write(
                            "⭐ Match Score:",
                            book["score"]
                        )

                        st.write(
                            book["description"][:250]
                        )

                    st.write("")