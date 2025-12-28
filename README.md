#📌 Resume Skill Extractor (Backend-Only, NLP-Based)

A backend-only Resume Skill Extractor API built using FastAPI and Natural Language Processing (NLP) techniques.
The system accepts resume PDFs via an API endpoint (tested using Swagger UI) and returns extracted technical skills using n-grams + Word2Vec semantic similarity.

This project demonstrates real-world resume parsing, semantic skill extraction, and clean backend API design, similar to how modern ATS systems work.

#🎯 Project Goals

Extract technical skills from unstructured resume PDFs

Handle both single-word and multi-word skills

Avoid fragile keyword matching

Provide a clean REST API for integration

Be interview-ready and production-style

🧠 Key Concepts Used

PDF text extraction

NLP preprocessing

n-gram phrase handling

Word2Vec embeddings

Cosine similarity

REST API with FastAPI

Swagger UI for testing

#🏗️ Architecture Overview
User
 │
 │ Upload PDF (Swagger UI)
 ▼
FastAPI Backend
 │
 ├── PDF Text Extraction (pdfplumber)
 ├── NLP Preprocessing (NLTK)
 ├── n-gram Generation
 ├── Word2Vec Semantic Matching
 │
 ▼
JSON Response (Extracted Skills)

#📁 Project Structure
resume-skill-extractor/
│
├── app/
│   ├── main.py              # FastAPI entry point
│   ├── pdf_utils.py         # PDF text extraction logic
│   ├── nlp_utils.py         # NLP preprocessing + n-grams
│   ├── skill_matcher.py     # Word2Vec + similarity logic
│
├── data/
│   └── resumes.csv          # Resume dataset for training
│
├── models/
│   └── word2vec.model       # Trained Word2Vec model
│
├── train_word2vec.py        # Offline training script
├── requirements.txt
└── README.md

#⚙️ Tech Stack
Backend

Python 3.9+

FastAPI

Uvicorn

NLP & ML

NLTK

Gensim (Word2Vec)

scikit-learn

PDF Processing

pdfplumber

#🔄 NLP Pipeline Explained
1️⃣ PDF Text Extraction

Extracts text from text-based PDFs

Gracefully handles empty or unreadable PDFs

(OCR intentionally not included to keep scope focused)

2️⃣ Text Preprocessing

Convert text to lowercase

Tokenization

Stopword removal

Punctuation removal

Normalization of broken spacing (common in Google Docs PDFs)

3️⃣ n-gram Generation

Unigrams → python

Bigrams → machine learning

Trigrams → deep neural network

This ensures multi-word skills are preserved.

4️⃣ Word2Vec Embeddings

Trained offline using a resume dataset

Skip-gram architecture

Generates semantic vector representations

Phrase vectors computed using average word embeddings

5️⃣ Skill Matching

Resume n-grams compared with predefined skill phrases

Cosine similarity used for semantic matching

Threshold tuning balances precision and recall

#🤖 Why Word2Vec Instead of Keyword Matching?
Keyword Matching	Word2Vec Matching
Exact string match	Semantic similarity
Misses variations	Handles synonyms
Brittle	Robust
Low recall	Higher recall

Example:

"ML Engineer" ≈ "Machine Learning"

#🌐 API Endpoints
🔹 Health Check
GET /health


Response:

{
  "status": "OK"
}

#🔹 Extract Skills
POST /extract-skills


Request

Content-Type: multipart/form-data

Field name: file

File type: PDF

Responses

✅ Skills Found

{
  "status": "success",
  "skills": ["python", "machine learning", "nlp"],
  "total_skills": 3,
  "message": "Skills extracted successfully."
}


⚠️ No Skills Detected

{
  "status": "no_skills",
  "skills": [],
  "total_skills": 0,
  "message": "Resume processed successfully, but no technical skills were detected."
}


❌ Unreadable PDF

{
  "status": "error",
  "skills": [],
  "total_skills": 0,
  "message": "Resume text could not be extracted."
}

#▶️ How to Run the Project
1️⃣ Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Download NLTK resources (one-time)
import nltk
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

4️⃣ Train Word2Vec model (one-time)
python train_word2vec.py


Ensure models/word2vec.model is created.

5️⃣ Start backend server
uvicorn app.main:app --reload

6️⃣ Open Swagger UI
http://127.0.0.1:8000/docs


Upload resume PDF → Extract skills.

#⚠️ Known Limitations

Scanned/image-based PDFs are not supported (OCR not enabled)

Skill extraction depends on dataset coverage

Very short resumes may yield no skills

#🎓 Interview-Ready Summary

“I built a backend-only resume skill extraction system using FastAPI and NLP. It uses n-grams and Word2Vec embeddings to perform semantic skill matching rather than simple keyword search, similar to real ATS systems.”

#🚀 Future Enhancements

OCR fallback for scanned resumes

Skill confidence scores

Skill categorization

Deployment (Docker / Cloud)

Logging and monitoring