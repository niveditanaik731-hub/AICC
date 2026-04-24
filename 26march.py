# Assignment (26/03/2026) - Movie Review Analyzer
# Simple Sentiment Analysis on 5 reviews

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Step 1: Create sample movie reviews
reviews = [
    "I absolutely loved this movie, it was fantastic!",
    "The plot was boring and predictable.",
    "Amazing acting and great direction, truly inspiring.",
    "Worst movie I have ever seen, total waste of time.",
    "It was okay, not too bad but not great either."
]

labels = ["Positive", "Negative", "Positive", "Negative", "Neutral"]

# Step 2: Convert text into features
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(reviews)

# Step 3: Train a simple classifier
model = MultinomialNB()
model.fit(X, labels)

# Step 4: Test on the same reviews
for i, review in enumerate(reviews):
    prediction = model.predict(vectorizer.transform([review]))
    print(f"Review: {review}")
    print(f"Predicted Sentiment: {prediction[0]}")
    print("---")

# Step 5: Test with a new review
new_review = "The movie was thrilling and kept me engaged till the end!"
prediction = model.predict(vectorizer.transform([new_review]))
print("New Review:", new_review)
print("Predicted Sentiment:", prediction[0])
