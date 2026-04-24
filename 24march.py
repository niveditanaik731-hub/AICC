# Assignment (24/03/2026) - Word Importance Explorer
# Using TF-IDF to identify top keywords

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Step 1: Create 5 sample documents
documents = [
    "I love studying data science and machine learning",
    "Machine learning helps in building predictive models",
    "Data science involves statistics, programming, and visualization",
    "Deep learning is a branch of machine learning",
    "Visualization makes data science results easy to understand"
]

# Step 2: Apply TF-IDF
vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(documents)

# Step 3: Convert to DataFrame
df = pd.DataFrame(X.toarray(), columns=vectorizer.get_feature_names_out())

print("---- TF-IDF Matrix ----")
print(df)

# Step 4: Identify top keywords per document
for i, doc in enumerate(documents):
    print(f"\nDocument {i+1}: {doc}")
    scores = df.iloc[i]
    top_keywords = scores.sort_values(ascending=False).head(3)
    print("Top Keywords:", list(top_keywords.index))
