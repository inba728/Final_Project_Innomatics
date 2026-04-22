from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load once
embeddings = HuggingFaceEmbeddings()

def get_answer(query):
    db = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )

    # ✅ Use similarity search with score
    results = db.similarity_search_with_score(query, k=3)

    if not results:
        return "ESCALATE", []

    # Lower score = better match
    best_score = results[0][1]

    # 🚨 Threshold check (IMPORTANT)
    if best_score > 1.5:
        return "ESCALATE", []

    docs = [doc for doc, score in results]

    context = " ".join([doc.page_content for doc in docs])

    answer = f"Based on the document:\n{context[:300]}..."

    return answer, docs