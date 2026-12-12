import os
import chromadb

from pathlib import Path
from functools import lru_cache
from dotenv import load_dotenv

from rag_service.embeddings import (
    embed_texts,
    embed_query
)

from rag_service.ingestion import create_chunks

load_dotenv()


@lru_cache(maxsize=1)
def get_collection():

    path = os.getenv(
        "CHROMA_PATH",
        "./data/chroma"
    )

    client = chromadb.PersistentClient(path=path)

    return client.get_or_create_collection(
        name="resolveai_knowledge",
        metadata={"hnsw:space": "cosine"}
    )


def add_document(filename, content):

    filename = Path(filename).name
    chunks = create_chunks(filename, content)

    if not chunks:
        raise ValueError(
            "Document contains no readable text"
        )

    texts = [chunk["text"] for chunk in chunks]

    embeddings = embed_texts(texts)

    ids = [
        f"{filename}:{c['page']}:{c['chunk']}"
        for c in chunks
    ]

    metadata = [
        {
            "source": c["source"],
            "page": c["page"],
            "chunk": c["chunk"]
        }
        for c in chunks
    ]

    collection = get_collection()

    collection.delete(
        where={"source": filename}
    )

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadata
    )

    return len(chunks)


def search_documents(question, top_k=3):

    collection = get_collection()

    count = collection.count()

    if count == 0:
        return []

    result = collection.query(
        query_embeddings=[embed_query(question)],
        n_results=min(top_k, count),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    matches = []

    for text, metadata, distance in zip(
        result["documents"][0],
        result["metadatas"][0],
        result["distances"][0]
    ):

        matches.append({
            "text": text,
            "source": metadata["source"],
            "page": metadata["page"],
            "distance": float(distance)
        })

    return matches


def list_documents():

    result = get_collection().get(
        include=["metadatas"]
    )

    return sorted({
        item["source"]
        for item in result["metadatas"]
    })


def delete_document(filename):

    collection = get_collection()

    existing = collection.get(
        where={"source": filename}
    )

    if not existing["ids"]:
        return False

    collection.delete(
        where={"source": filename}
    )

    return True
