# app/skill_matcher.py
from gensim.models import Word2Vec
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = Word2Vec.load("models/word2vec.model")

SKILL_LIST = [
    "python", "java", "c++", "c", "c#", "javascript", "typescript", "r", "go", "ruby", "scala", "bash", "shell scripting",
    "machine learning", "deep learning", "nlp", "computer vision", "reinforcement learning", "tensorflow", "pytorch", "keras", "scikit-learn", "xgboost", "lightgbm",
    "data analysis", "data visualization", "pandas", "numpy", "matplotlib", "seaborn", "plotly", "sql", "nosql", "mongodb", "postgresql", "mysql", "hive", "spark", "hadoop",
    "fastapi", "flask", "django", "rest api", "graphql", "nodejs", "express", "springboot",
    "docker", "kubernetes", "aws", "azure", "gcp", "terraform", "ansible", "jenkins", "ci/cd",
    "git", "github", "bitbucket", "linux", "unix", "microservices", "agile", "scrum", "oop", "data structures", "algorithms"
]


def phrase_vector(phrase):
    words = phrase.split()
    vectors = [model.wv[w] for w in words if w in model.wv]
    return np.mean(vectors, axis=0) if vectors else None

def extract_skills(resume_phrases, threshold=0.65):
    found_skills = set()

    for phrase in resume_phrases:
        phrase_vec = phrase_vector(phrase)
        if phrase_vec is None:
            continue

        for skill in SKILL_LIST:
            skill_vec = phrase_vector(skill)
            if skill_vec is None:
                continue

            similarity = cosine_similarity(
                [phrase_vec], [skill_vec]
            )[0][0]

            if similarity >= threshold:
                found_skills.add(skill)

    return list(found_skills)
