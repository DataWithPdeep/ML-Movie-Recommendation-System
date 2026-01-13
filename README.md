# 🎬 Movie Recommendation System

This project is a **Content-Based Movie Recommendation System** built using **Python**, **Pandas**, **NLTK**, and **Scikit-learn**.  
It recommends movies based on textual similarity of movie descriptions using **TF-IDF** and **Cosine Similarity**.

---

# Features

- Uses movie **overview, genres, and tagline**
- Text preprocessing using **NLTK**
- TF-IDF Vectorization with **unigrams & bigrams**
- Movie similarity calculated using **Cosine Similarity**
- Recommends top N similar movies

---

# Dataset

- File: `movies_metadata.csv`
- Source: Kaggle (TMDB Movies Metadata)
- Used Columns:
  - `title`
  - `overview`
  - `genres`
  - `tagline`
  - `vote_average`
  - `popularity`

---

# Tech Stack

- Python 
- Pandas
- NumPy
- NLTK
- Scikit-learn
- Matplotlib & Seaborn

---

# Workflow

1. Load dataset
2. Remove duplicates & handle missing values
3. Extract genres using `ast.literal_eval`
4. Combine text columns into single **tags** column
5. Text preprocessing:
   - Lowercase
   - Remove punctuation
   - Remove stopwords
   - Lemmatization
6. Convert text into vectors using **TF-IDF**
7. Compute similarity using **Cosine Similarity**
8. Recommend similar movies

---

# Recommendation Function

```python
recomnend('Avatar')
