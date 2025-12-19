from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match_score(resume_text: str, keywords: list[str]) -> float:
    documents = [resume_text, " ".join(keywords)]
    tfidf = TfidfVectorizer()
    vectors = tfidf.fit_transform(documents)
    score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    return round(score * 100, 2)
