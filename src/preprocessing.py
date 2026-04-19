import spacy
import re
from data.synonyms import SYNONYMS

# Load spaCy model
nlp = spacy.load("en_core_web_sm")



def clean_text(text):
    """
    Basic text cleaning:
    - Lowercase
    - Remove special characters
    - Remove extra spaces
    """
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def apply_synonyms(tokens):
    """
    Replace tokens using synonym dictionary
    """
    normalized_tokens = []
    for token in tokens:
        token = SYNONYMS.get(token, token)
        normalized_tokens.append(token)
    return normalized_tokens


def preprocess(text):
    """
    Full preprocessing pipeline:
    - Clean text
    - NLP processing (lemmatization)
    - Remove stopwords
    - Apply synonyms
    """

    # Step 1: Clean text
    text = clean_text(text)

    # Step 2: spaCy processing
    doc = nlp(text)

    tokens = []
    for token in doc:
        if not token.is_stop and token.is_alpha:
            lemma = token.lemma_.lower()
            tokens.append(lemma)

    # Step 3: Apply synonyms
    tokens = apply_synonyms(tokens)

    # Step 4: Join back to string
    return " ".join(tokens)