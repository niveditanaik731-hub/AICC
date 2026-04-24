
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB


data = {
    "Email": [
        "Win a free lottery now!!!",
        "Meeting scheduled at 10 AM tomorrow",
        "Urgent offer: claim your prize",
        "Project report attached, please review",
        "Congratulations, you won cash reward"
    ],
    "Label": ["Spam", "Not Spam", "Spam", "Not Spam", "Spam"]
}

df = pd.DataFrame(data)


vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["Email"])
y = df["Label"]


model = MultinomialNB()
model.fit(X, y)


test_email = ["Free money waiting for you"]
test_features = vectorizer.transform(test_email)
prediction = model.predict(test_features)

print("Test Email:", test_email[0])
print("Prediction:", prediction[0])
