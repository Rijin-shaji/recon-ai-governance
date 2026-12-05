
from document_loader import load_documents
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import json
import re
from pathlib import Path


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

STORE_DIR = BASE_DIR / "vector_store"
INDEX_PATH = STORE_DIR / "northwind.index"
CHUNKS_PATH = STORE_DIR / "chunks.json"


# --------------------------------------------------
# 2. LOAD EMBEDDING MODEL
# --------------------------------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")


# --------------------------------------------------
# 3. CREATE DOCUMENT CHUNKS
# --------------------------------------------------

def create_chunks(documents, chunk_size=1000, overlap=150):

    chunks = []

    for document in documents:

        source = document["source"]
        content = document["content"]

        # Split document using Markdown headings
        sections = re.split(
            r"(?m)^(#{1,6}\s+.+)$",
            content
        )

        current_section = "Introduction"

        for part in sections:

            part = part.strip()

            if not part:
                continue

            # Identify section heading
            if re.match(r"^#{1,6}\s+", part):

                current_section = re.sub(
                    r"^#{1,6}\s+",
                    "",
                    part
                ).strip()

                continue

            # Split content into paragraphs
            paragraphs = [
                p.strip()
                for p in re.split(r"\n\s*\n", part)
                if p.strip()
            ]

            current_text = ""

            for paragraph in paragraphs:

                candidate = (
                    current_text + "\n\n" + paragraph
                    if current_text else paragraph
                )

                if len(candidate) <= chunk_size:

                    current_text = candidate
                    continue

                # Save previous chunk
                if current_text:

                    chunks.append({
                        "source": source,
                        "section": current_section,
                        "content": current_text
                    })

                # Handle oversized paragraphs
                if len(paragraph) > chunk_size:

                    start = 0

                    while start < len(paragraph):

                        end = start + chunk_size

                        chunks.append({
                            "source": source,
                            "section": current_section,
                            "content": paragraph[start:end]
                        })

                        if end >= len(paragraph):
                            break

                        start = end - overlap

                    current_text = ""

                else:

                    current_text = paragraph

            # Save remaining content
            if current_text:

                chunks.append({
                    "source": source,
                    "section": current_section,
                    "content": current_text
                })

    return chunks


# --------------------------------------------------
# 4. CREATE FAISS VECTOR STORE
# --------------------------------------------------

def create_vector_store(chunks):

    if not chunks:
        raise ValueError("No document chunks available")

    texts = [
        chunk["content"]
        for chunk in chunks
    ]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True
    )

    embeddings = np.asarray(
        embeddings,
        dtype="float32"
    )

    dimension = embeddings.shape[1]

    # Normalized vectors + inner product = cosine similarity
    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    return index, chunks


# --------------------------------------------------
# 5. SEARCH DOCUMENTS
# --------------------------------------------------

def search_documents(question, index, chunks, top_k=4):

    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    if index.ntotal == 0:
        return []

    question_embedding = model.encode(
        [question],
        normalize_embeddings=True,
        convert_to_numpy=True
    )

    question_embedding = np.asarray(
        question_embedding,
        dtype="float32"
    )

    top_k = min(top_k, index.ntotal)

    scores, indices = index.search(
        question_embedding,
        top_k
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        chunk = chunks[idx]

        results.append({
            "score": float(score),
            "source": chunk["source"],
            "section": chunk.get("section", "Unknown"),
            "content": chunk["content"]
        })

    return results


# --------------------------------------------------
# 6. SAVE FAISS INDEX
# --------------------------------------------------

def save_vector_store(index):

    STORE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    faiss.write_index(
        index,
        str(INDEX_PATH)
    )

    print(f"FAISS index saved: {INDEX_PATH}")


# --------------------------------------------------
# 7. SAVE CHUNKS
# --------------------------------------------------

def save_chunks(chunks):

    STORE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        CHUNKS_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            chunks,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"Chunks saved: {CHUNKS_PATH}")


# --------------------------------------------------
# 8. LOAD EXISTING VECTOR STORE
# --------------------------------------------------

def load_vector_store():

    if not INDEX_PATH.exists() or not CHUNKS_PATH.exists():

        raise FileNotFoundError(
            "Vector store files not found. Build the vector store first."
        )

    index = faiss.read_index(
        str(INDEX_PATH)
    )

    with open(
        CHUNKS_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    if index.ntotal != len(chunks):

        raise ValueError(
            "FAISS index and chunks.json are out of sync"
        )

    return index, chunks


# --------------------------------------------------
# 9. BUILD AND TEST VECTOR STORE
# --------------------------------------------------

if __name__ == "__main__":

    print("\nLoading company documents...")

    documents = load_documents()

    print(f"Documents loaded: {len(documents)}")


    print("\nCreating document chunks...")

    chunks = create_chunks(documents)

    print(f"Total chunks created: {len(chunks)}")


    print("\nCreating embeddings and FAISS index...")

    index, stored_chunks = create_vector_store(chunks)

    print(f"Vectors stored in FAISS: {index.ntotal}")


    print("\nSaving vector store...")

    save_vector_store(index)

    save_chunks(stored_chunks)


    # Test retrieval
    print("\nTesting semantic search...")

    test_questions = [

        "Can I deploy to production on Friday if CI has passed?",

        "Can I push my changes live before the weekend?",

        "Who needs to approve a Friday release?",

        "Does passing CI mean I can deploy?",

        "What should I do during a production incident?"

    ]


    for question in test_questions:

        print("\n" + "=" * 70)

        print("QUESTION:", question)

        results = search_documents(
            question,
            index,
            stored_chunks,
            top_k=3
        )

        for result in results:

            print("\nSource:", result["source"])

            print("Section:", result["section"])

            print(
                "Similarity:",
                round(result["score"], 3)
            )

            print(
                "Content:",
                result["content"][:300]
            )

    print("\nVector retrieval completed!")
