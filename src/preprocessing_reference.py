"""
Reference preprocessing function used in the sentiment analysis notebook.
This file is included for readability and portfolio presentation.
The main executable workflow is available in the notebook.
"""

import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

STOP_WORDS = set(stopwords.words("english"))
LEMMATIZER = WordNetLemmatizer()


def clean_tweet(text: str) -> str:
    """Clean a tweet by removing URLs, mentions, hashtags, punctuation, stopwords, and applying lemmatization."""
    if text is None:
        return ""

    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#", "", text)
    text = re.sub(r"[^a-z\s]", "", text)

    tokens = text.split()
    tokens = [word for word in tokens if word not in STOP_WORDS]
    tokens = [LEMMATIZER.lemmatize(word) for word in tokens]

    return " ".join(tokens)
