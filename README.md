# 📚 AI-Powered NLP Book Recommendation System

An AI-based semantic book recommendation website built using NLP, Sentence Transformers, Cosine Similarity, and Streamlit.

The system understands user preferences using Natural Language Processing and recommends books based on semantic similarity and genre understanding.

---

# Features

* Personalized book recommendations
* NLP-based semantic understanding
* Transformer embeddings using Sentence Transformers
* Mood and genre-based recommendation
* Interactive Streamlit website UI
* Book data fetched using OpenLibrary API
* Cosine similarity ranking
* Modern responsive UI

---

# Technologies Used

* Python
* Streamlit
* Sentence Transformers
* Scikit-learn
* OpenLibrary API
* NLP
* Cosine Similarity
* Transformers

---

# 📂 Project Structure

```bash
Book_recommender/
│
├── app.py
├── requirements.txt
├── README.md
│
├── api/
│   └── google_books.py
│
├── recommender/
│   └── recommendation_engine.py
│
├── nlp/
│   ├── embeddings.py
│   └── mood_analysis.py
│
├── utils/
│   └── genre_detector.py
│
└── assets/
    └── background.jpg
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AI-NLP-Book-Recommendation-System.git
```

Move into the project folder:

```bash
cd AI-NLP-Book-Recommendation-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

```bash
streamlit run app.py
```

---

# 🧠 How It Works

1. User enters book preferences
2. NLP analyzes the input
3. Sentence Transformers create semantic embeddings
4. OpenLibrary API fetches books
5. Cosine similarity ranks books
6. Top recommendations are displayed

---

# 🚀 Future Improvements

* Gemini API integration
* Better semantic search
* User login system
* Personalized recommendation history
* Vector database integration
* Collaborative filtering
* Advanced UI animations

---

# 👨‍💻 Author

Kuntal Dhake

MSc Data Science Student
