from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

INDEXES = {
    "academic": ["B.Tech graduation requires 160 credits and minimum CGPA 5.0."],
    "hostel": ["Hostel mess rebate requires 5 days prior written warden approval."],
}

def search_index(name: str, query: str) -> tuple[str, float]:
    docs = INDEXES[name]
    v = TfidfVectorizer().fit(docs + [query])
    sim = float(cosine_similarity(v.transform([query]), v.transform(docs))[0][0])
    return docs[0], sim

def agentic_rag(query: str) -> str:
    target = "hostel" if any(k in query.lower() for k in ["mess", "room", "warden"]) else "academic"
    doc, score = search_index(target, query)
    if score < 0.18:  # CRAG relevance gate -> rewrite query
        rewritten = query + " credits CGPA graduation" if target == "academic" else query + " warden approval"
        doc, score = search_index(target, rewritten)
        return f"[REWRITTEN sim={score:.2f}] {doc}"
    return f"[DIRECT sim={score:.2f}] {doc}"

if __name__ == "__main__":
    print(agentic_rag("How do I finish my degree?"))
    print(agentic_rag("How to get a hostel mess fee rebate?"))
