# Mini Movie Information Retrieval System Using TF-IDF

## 1. Project Objective
The objective of this project is to design and implement a simple Information Retrieval System for movie search. The user enters a query, and the system returns the most relevant movies based on their descriptions.

## 2. Data Source
The project uses a small CSV dataset named `movies.csv`. It contains movie titles and movie overviews. Each movie overview is treated as one document in the corpus.

## 3. Preprocessing
The system applies text preprocessing before indexing:

- Lowercase conversion: converts all text to small letters.
- Punctuation removal: removes symbols and special characters.
- Stop word removal: removes common English words using TF-IDF vectorizer.
- Text normalization: makes all text consistent and clean.

## 4. Indexed Corpus
The indexed corpus is built using TF-IDF. TF-IDF converts text documents into numerical vectors. Important words get higher weights, while common words get lower weights.

## 5. Storage and Retrieval
The system stores the TF-IDF matrix in memory. When the user enters a query, the query is converted into a TF-IDF vector, then compared with all movie vectors using cosine similarity.

## 6. Search Interface
The project uses Streamlit to create a simple web interface. The user writes a search query and the system displays the top matching movie results with similarity scores.

## 7. Evaluation
The system can be evaluated using Precision, Recall, and F1-score.

Precision = Relevant retrieved results / Total retrieved results

Recall = Relevant retrieved results / Total relevant results

F1-score = 2 × Precision × Recall / (Precision + Recall)

## 8. Conclusion
This project demonstrates the main steps of an Information Retrieval System: data collection, preprocessing, indexing, retrieval, ranking, and evaluation. It is simple, easy to explain, and suitable for an academic IR practical project.
