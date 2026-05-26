# Semantic Similarity Search App

A simple beginner-friendly semantic similarity search application built with Python, Streamlit, Hugging Face sentence-transformers, and FAISS.

## Live Deployment

[Open the deployed Streamlit app](https://similarity-search-rcoem.streamlit.app/)

## About

This project demonstrates semantic similarity search using embeddings and a vector database. Users can enter natural language queries, and the app retrieves the most semantically similar text chunks from sample TXT documents.

## Description

The app loads sample `.txt` files from the `documents` folder, generates embeddings using the Hugging Face sentence-transformers model `all-MiniLM-L6-v2`, stores those embeddings in a FAISS vector database, and returns the top 3 most similar text chunks with similarity scores.

## Assignment Criteria

| Requirement | Status |
|---|---|
| Generate embeddings using a Hugging Face model | Complete |
| Use model `all-MiniLM-L6-v2` | Complete |
| Store embeddings in a vector database | Complete, using FAISS |
| Build a UI using Gradio or Streamlit | Complete, using Streamlit |
| Search documents using natural language | Complete |
| Retrieve the most semantically similar results | Complete |
| Return top 3 results with similarity scores | Complete |
| Deploy the application | Complete |
| Submit the deployment link | https://similarity-search-rcoem.streamlit.app/ |

## Folder Structure

```text
project/
├── app.py
├── requirements.txt
├── README.md
└── documents/
    ├── ai.txt
    ├── python.txt
    └── cloud.txt
```

## How It Works

1. The app reads all `.txt` files inside the `documents` folder.
2. Each document is split into simple text chunks.
3. The Hugging Face model `all-MiniLM-L6-v2` converts each chunk into an embedding.
4. FAISS stores the embeddings for fast similarity search.
5. The user enters a query in the Streamlit UI.
6. The app shows the top 3 most similar chunks with similarity scores.

## Run Locally

Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
python -m streamlit run app.py
```

Open the local URL shown in the terminal, usually:

```text
http://localhost:8501
```

## Push to GitHub

Commit and push changes to the GitHub repository:

```bash
git add .
git commit -m "Update README with deployment details"
git push origin master
```

Repository: [Pranav0931/Similarity-Search](https://github.com/Pranav0931/Similarity-Search.git)

## Deploy on Streamlit Cloud

1. Push this project to a GitHub repository.
2. Go to [Streamlit Cloud](https://streamlit.io/cloud).
3. Sign in with GitHub.
4. Click **New app**.
5. Select your repository.
6. Set the main file path to:

```text
app.py
```

7. Click **Deploy**.

Streamlit Cloud will install the packages from `requirements.txt` and run the app online.

This project is deployed at:

```text
https://similarity-search-rcoem.streamlit.app/
```

## Example Queries

Try searches like:

```text
What is artificial intelligence?
```

```text
Why is Python good for beginners?
```

```text
How does cloud computing help businesses?
```
