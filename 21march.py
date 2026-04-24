# Assignment (19/03/2026) - Build a Text Cleaner
# Text preprocessing: punctuation removal, lowercasing, stopword removal

import re
import nltk
from nltk.corpus import stopwords

# Download stopwords (run once)
nltk.download("stopwords")

# Step 1: Define text cleaner function
def text_cleaner(text):
    # Lowercase
    text = text.lower()
    # Remove punctuation
    text = re.sub(r"[^\w\s]", "", text)
    # Tokenize
    words = text.split()
    # Remove stopwords
    stop_words = set(stopwords.words("english"))
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

# Step 2: Test with sample sentences
sentences = [
    "OMG!!! This movie is soooo good!!!",
    "I can't wait to meet you tomorrow :)",
    "Please send me the report ASAP!!!"
]

for s in sentences:
    print("Original:", s)
    print("Cleaned :", text_cleaner(s))
    print("---")
