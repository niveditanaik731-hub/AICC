# Assignment (03/04/2026) - NLP Mini App
# Keyword Extractor using TF-IDF

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Step 1: Sample documents (could be reviews, articles, etc.)
documents = [
    "The movie had stunning visuals and great acting.",
    "This product is affordable and works really well.",
    "The lecture explained machine learning concepts clearly.",
    "The food was delicious but service was slow.",
    "Data science combines statistics, programming, and domain knowledge."
]

# Step 2: Apply TF-IDF
vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(documents)

# Step 3: Convert to DataFrame
df = pd.DataFrame(X.toarray(), columns=vectorizer.get_feature_names_out())

# Step 4: Extract top keywords per document
for i, doc in enumerate(documents):
    scores = df.iloc[i]
    top_keywords = scores.sort_values(ascending=False).head(3)
    print(f"\nDocument {i+1}: {doc}")
    print("Top Keywords:", list(top_keywords.index))
