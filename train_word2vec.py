import os
import pandas as pd
from gensim.models import Word2Vec
import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt")

# Ensure directories exist
os.makedirs("models", exist_ok=True)

df = pd.read_csv("data/resumes.csv")

# Combine all text
text = " ".join(df.fillna("").astype(str).values.flatten())

print("Text length:", len(text))
if len(text.strip()) == 0:
    raise ValueError("❌ Dataset text is EMPTY")

tokens = word_tokenize(text.lower())
tokens = [t for t in tokens if t.isalpha() and len(t) > 1]

print("Token count:", len(tokens))
if len(tokens) == 0:
    raise ValueError("❌ No valid tokens after preprocessing")

# Split into sentences
sentences = [tokens[i:i+20] for i in range(0, len(tokens), 20)]

model = Word2Vec(
    sentences=sentences,
    vector_size=100,
    window=5,
    min_count=1,
    sg=1,
    workers=4
)

print("Vocab size:", len(model.wv))
if len(model.wv) == 0:
    raise ValueError("❌ Word2Vec vocabulary is EMPTY")

model.save("models/word2vec.model")
print("✅ Word2Vec model saved successfully")
