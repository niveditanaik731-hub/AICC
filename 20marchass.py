# Assignment (12/03/2026) - Text Challenges
# Preprocessing messy sentences

import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download resources (run once)
nltk.download("stopwords")
nltk.download("wordnet")

# Step 1: Sample messy sentences
sentences = [
    "omg u rly gonna do dat? 😂",
    "I luvvv this movie soooo muchhh!!!",
    "Brooo, that’s lit 🔥🔥🔥",
    "Gimme ur num asap plzzz",
    "Wht r u doin rn?",
    "This food is amazin!!! 🤤",
    "Idk if I shud go…",
    "Pls send me d doc asap",
    "Bruh, u serious??",
    "Thx 4 ur hlp 🙏",
    "Lol dat was crazzzyyy",
    "Can’t w8 2 meet u 💕",
    "Hehe u r da best",
    "Smthin fishy bout dis deal",
    "Hahaha 😂😂😂 omg stoppp",
    "Yaar party mast thi 🤩",
    "Gud mrng, hv a nyc day",
    "Whtsup brooo 🤙",
    "Chillax, it’s all gud",
    "Tmrw gonna b epicccc!!!"
]

# Step 2: Define preprocessing functions
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words("english"))

def clean_text(text):
    # Lowercase
    text = text.lower()
    # Remove emojis
    text = re.sub(r"[^\w\s]", "", text)
    # Replace slang/abbreviations (simple dictionary)
    slang_dict = {
        "omg": "oh my god", "luv": "love", "plzzz": "please", "wht": "what",
        "rn": "right now", "idk": "i do not know", "shud": "should",
        "pls": "please", "ur": "your", "thx": "thanks", "tmrw": "tomorrow",
        "gud": "good", "nyc": "nice", "brooo": "bro", "lit": "exciting",
        "mast": "awesome", "hv": "have"
    }
    for slang, proper in slang_dict.items():
        text = text.replace(slang, proper)
    # Remove repeated characters (e.g., soooo → so)
    text = re.sub(r"(.)\1{2,}", r"\1", text)
    # Tokenize
    words = text.split()
    # Remove stopwords and lemmatize
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
    return " ".join(words)

# Step 3: Apply preprocessing
cleaned_sentences = [clean_text(s) for s in sentences]

# Step 4: Show results
for original, cleaned in zip(sentences, cleaned_sentences):
    print("Original:", original)
    print("Cleaned :", cleaned)
    print("---")
