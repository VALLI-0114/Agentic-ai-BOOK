from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

CORPUS = [
    "Ordinance 4.1: Minimum attendance is 75%; medical condonation allows down to 65%.",
    "Ordinance 7.2: Supplementary exam registration closes 7 days before exam start.",
    "Hostel Rule 2.4: Main gate closes at 10:30 PM on weekdays.",
]
vec = TfidfVectorizer(stop_words="english").fit(CORPUS)
doc_mat = vec.transform(CORPUS)

def retrieve(query: str, threshold: float = 0.15) -> str | None:
    sims = cosine_similarity(vec.transform([query]), doc_mat)[0]
    best_i = int(sims.argmax())
    return CORPUS[best_i] if sims[best_i] >= threshold else None

def answer_no_rag(query: str) -> str:
    return "Guessed from weights: Attendance requirement is usually 80%."

def answer_with_rag(query: str) -> str:
    ctx = retrieve(query)
    if not ctx:
        return "Abstained: No supporting university ordinance found."
    return f"Grounded Answer based on [{ctx}]"

if __name__ == "__main__":
    for q in ["What is minimum attendance with medical condonation?", "What is the campus shuttle bus fare?"]:
        print("Q:", q)
        print("  No-RAG:", answer_no_rag(q))
        print("  RAG   :", answer_with_rag(q))
