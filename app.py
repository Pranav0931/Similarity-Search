from pathlib import Path

import faiss
import numpy as np
import streamlit as st
from sentence_transformers import SentenceTransformer


DOCUMENTS_FOLDER = Path("documents")
MODEL_NAME = "all-MiniLM-L6-v2"
TOP_K = 3


def split_text_into_chunks(text, chunk_size=500, overlap=50):
    """Split long text into smaller chunks so search results are easier to read."""
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start = end - overlap

    return chunks


@st.cache_resource
def load_model():
    """Load the Hugging Face sentence-transformers model once."""
    return SentenceTransformer(MODEL_NAME)


@st.cache_resource
def build_faiss_index():
    """Read TXT documents, create embeddings, and store them in FAISS."""
    model = load_model()
    text_chunks = []

    for file_path in sorted(DOCUMENTS_FOLDER.glob("*.txt")):
        text = file_path.read_text(encoding="utf-8")
        chunks = split_text_into_chunks(text)

        for chunk in chunks:
            text_chunks.append(
                {
                    "source": file_path.name,
                    "text": chunk,
                }
            )

    if not text_chunks:
        return None, []

    texts = [chunk["text"] for chunk in text_chunks]

    # Convert text chunks into vectors. normalize_embeddings=True makes inner
    # product search behave like cosine similarity.
    embeddings = model.encode(texts, normalize_embeddings=True)
    embeddings = np.array(embeddings, dtype="float32")

    embedding_dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(embedding_dimension)
    index.add(embeddings)

    return index, text_chunks


def search_documents(query, index, text_chunks):
    """Search the FAISS index and return the top matching text chunks."""
    model = load_model()

    query_embedding = model.encode([query], normalize_embeddings=True)
    query_embedding = np.array(query_embedding, dtype="float32")

    scores, indices = index.search(query_embedding, TOP_K)

    results = []
    for score, index_position in zip(scores[0], indices[0]):
        if index_position == -1:
            continue

        result = text_chunks[index_position].copy()
        result["score"] = float(score)
        results.append(result)

    return results


st.title("Semantic Similarity Search")

st.write("Search sample TXT documents using natural language.")

index, text_chunks = build_faiss_index()

query = st.text_input("Enter your search query")
search_clicked = st.button("Search")

st.subheader("Results")

if index is None:
    st.warning("No TXT documents found in the documents folder.")
elif search_clicked:
    if not query.strip():
        st.info("Please enter a search query.")
    else:
        results = search_documents(query, index, text_chunks)

        for result_number, result in enumerate(results, start=1):
            st.markdown(f"### Result {result_number}")
            st.write(f"**Source:** {result['source']}")
            st.write(f"**Similarity score:** {result['score']:.4f}")
            st.write(result["text"])
else:
    st.info("Enter a query and click Search to see the top 3 results.")
