# app/nlp_utils.py
import nltk
import string
from nltk.corpus import stopwords
from nltk.util import ngrams
from nltk.tokenize import word_tokenize

stop_words = set(stopwords.words("english"))

def preprocess(text):
    text = text.lower()
    tokens = word_tokenize(text)
    tokens = [
        t for t in tokens
        if t.isalpha() and t not in stop_words and t not in string.punctuation
    ]
    return tokens

def generate_ngrams(tokens):
    unigrams = tokens
    bigrams = [" ".join(bg) for bg in ngrams(tokens, 2)]
    trigrams = [" ".join(tg) for tg in ngrams(tokens, 3)]
    return set(unigrams + bigrams + trigrams)
