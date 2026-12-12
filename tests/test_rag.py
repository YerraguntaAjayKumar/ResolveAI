import pytest

from rag_service import retrieval
from rag_service.ingestion import (
    create_chunks,
    extract_pages
)


@pytest.fixture
def sample_match():

    return {
        "text": "Passwords expire every 90 days.",
        "source": "it_policy.txt",
        "page": 1,
        "distance": 0.1
    }


def test_text_extraction():

    pages = extract_pages(
        "test.txt",
        b"Employee IT policy"
    )

    assert pages == [(1, "Employee IT policy")]


def test_chunk_creation():

    chunks = create_chunks(
        "test.txt",
        b"Employee IT policy"
    )

    assert len(chunks) == 1
    assert chunks[0]["source"] == "test.txt"


def test_chunk_size():

    chunks = create_chunks(
        "test.txt",
        b"Employee policy. " * 100
    )

    assert len(chunks) > 1

    assert all(
        len(chunk["text"]) <= 500
        for chunk in chunks
    )


def test_unsupported_file():

    with pytest.raises(ValueError):

        extract_pages(
            "test.exe",
            b"Invalid document"
        )


def test_rag_answer(monkeypatch, sample_match):

    monkeypatch.setattr(
        retrieval,
        "search_documents",
        lambda question, top_k: [sample_match]
    )

    monkeypatch.setattr(
        retrieval,
        "generate_answer",
        lambda question, context: "Every 90 days. [1]"
    )

    result = retrieval.retrieve_answer(
        "When should I reset my password?"
    )

    assert "90 days" in result["answer"]
    assert "it_policy.txt" in result["sources"][0]


def test_no_relevant_documents(monkeypatch):

    monkeypatch.setattr(
        retrieval,
        "search_documents",
        lambda question, top_k: []
    )

    def unexpected_call(*args):
        pytest.fail("LLM should not be called")

    monkeypatch.setattr(
        retrieval,
        "generate_answer",
        unexpected_call
    )

    result = retrieval.retrieve_answer(
        "Unknown question"
    )

    assert result["sources"] == []
    assert result["answer"] == (
        "No relevant information found."
    )


def test_distance_filter(monkeypatch, sample_match):

    sample_match["distance"] = 1.5

    monkeypatch.setattr(
        retrieval,
        "search_documents",
        lambda question, top_k: [sample_match]
    )

    result = retrieval.retrieve_answer(
        "Unrelated question"
    )

    assert result["sources"] == []


def test_empty_question():

    result = retrieval.retrieve_answer("   ")

    assert result["sources"] == []
