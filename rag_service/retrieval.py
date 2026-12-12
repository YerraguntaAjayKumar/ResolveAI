import os

from rag_service.vector_store import search_documents
from rag_service.llm import generate_answer

MAX_DISTANCE = float(
    os.getenv("RAG_MAX_DISTANCE", "0.65")
)

NO_ANSWER = "No relevant information found."


def retrieve_answer(question, top_k=3):

    question = question.strip()

    if not question:
        return {
            "answer": NO_ANSWER,
            "sources": []
        }

    matches = search_documents(
        question,
        top_k
    )

    relevant = [
        match for match in matches
        if match["distance"] <= MAX_DISTANCE
    ]

    if not relevant:
        return {
            "answer": NO_ANSWER,
            "sources": []
        }

    context = "\n\n".join(
        f"[{i+1}] Source: {match['source']}, "
        f"Page: {match['page']}\n{match['text']}"
        for i, match in enumerate(relevant)
    )

    answer = generate_answer(
        question,
        context
    )

    if (
        answer.strip().rstrip(".").lower()
        == NO_ANSWER.rstrip(".").lower()
    ):
        return {
            "answer": NO_ANSWER,
            "sources": []
        }

    sources = [
        f"[{i+1}] {match['source']} - Page {match['page']}"
        for i, match in enumerate(relevant)
    ]

    return {
        "answer": answer,
        "sources": sources
    }
