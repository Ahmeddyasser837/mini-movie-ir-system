import re
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -----------------------------
# Text preprocessing function
# -----------------------------
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

# -----------------------------
# Load dataset
# -----------------------------
df = pd.read_csv("movies.csv")
df["overview"] = df["overview"].fillna("")
df["clean_overview"] = df["overview"].apply(clean_text)

# -----------------------------
# Build TF-IDF index
# -----------------------------
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(df["clean_overview"])

# -----------------------------
# Search function
# -----------------------------
def search_movies(query, top_n=5):
    clean_query = clean_text(query)
    query_vector = vectorizer.transform([clean_query])
    similarity_scores = cosine_similarity(query_vector, tfidf_matrix).flatten()

    results = df.copy()
    results["similarity"] = similarity_scores
    results = results.sort_values(by="similarity", ascending=False).head(top_n)
    return results[["title", "overview", "similarity"]]

# -----------------------------
# Streamlit User Interface
# -----------------------------
st.set_page_config(page_title="Mini Movie IR System", page_icon="🎬")

st.title("🎬 Mini Movie Information Retrieval System")
st.write("Search for movies using keywords. Example: space, love, football, cyber, magic")

query = st.text_input("Enter your search query:")

if query:
    st.subheader("Search Results")
    results = search_movies(query)

    for index, row in results.iterrows():
        st.markdown(f"### {row['title']}")
        st.write(row["overview"])
        st.write(f"Similarity Score: {row['similarity']:.3f}")
        st.divider()
else:
    st.info("Type a word to start searching.")
