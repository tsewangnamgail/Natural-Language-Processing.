# app/main.py

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.pdf_utils import extract_text_from_pdf
from app.nlp_utils import preprocess, generate_ngrams
from app.skill_matcher import extract_skills


# --------------------------------------------------
# Create FastAPI app
# --------------------------------------------------
app = FastAPI(
    title="Resume Skill Extractor",
    description="Extract technical skills from resume PDFs using NLP + Word2Vec",
    version="1.0.0",
)


# --------------------------------------------------
# Enable CORS (required for React frontend)
# --------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# Health check endpoint
# --------------------------------------------------
@app.get("/health")
def health_check():
    return {"status": "OK"}


# --------------------------------------------------
# Main skill extraction endpoint
# --------------------------------------------------
@app.post("/extract-skills")
async def extract_resume_skills(file: UploadFile = File(...)):
    """
    Accepts a resume PDF file and returns extracted technical skills.
    """

    # 1️⃣ Validate file type
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    # 2️⃣ Extract text from PDF
    text = extract_text_from_pdf(file.file)

    if not text.strip():
        return {
            "skills": [],
            "message": "Empty or unreadable PDF"
        }

    # 3️⃣ NLP preprocessing
    tokens = preprocess(text)

    if not tokens:
        return {
            "skills": [],
            "message": "No valid text found after preprocessing"
        }

    # 4️⃣ Generate n-grams (uni + bi + tri)
    phrases = generate_ngrams(tokens)

    # 5️⃣ Extract skills using Word2Vec similarity
    skills = extract_skills(phrases)

    # 6️⃣ Return response
    return {
        "skills": skills,
        "total_skills": len(skills)
    }
