from pathlib import Path
from io import BytesIO
from pypdf import PdfReader

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)


def extract_pages(filename, content):

    extension = Path(filename).suffix.lower()

    if extension == ".txt":
        return [(1, content.decode("utf-8-sig"))]

    if extension == ".pdf":
        reader = PdfReader(BytesIO(content))

        return [
            (i + 1, page.extract_text() or "")
            for i, page in enumerate(reader.pages)
        ]

    raise ValueError(
        "Only PDF and TXT files are supported"
    )


def create_chunks(filename, content):

    pages = extract_pages(filename, content)
    chunks = []

    for page_number, text in pages:

        for index, chunk in enumerate(
            splitter.split_text(text)
        ):

            if chunk.strip():

                chunks.append({
                    "text": chunk,
                    "source": filename,
                    "page": page_number,
                    "chunk": index
                })

    return chunks
