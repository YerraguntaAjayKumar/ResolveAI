from functools import lru_cache
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def get_embedding_model():
    return SentenceTransformer(MODEL_NAME)


def embed_texts(texts):
    model = get_embedding_model()

    vectors = model.encode(
        texts,
        normalize_embeddings=True
    )

    return vectors.tolist()


def embed_query(question):
    return embed_texts([question])[0]
