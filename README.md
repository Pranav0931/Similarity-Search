# Semantic Similarity Search App

A simple beginner-friendly semantic similarity search application built with Python, Streamlit, Hugging Face sentence-transformers, and FAISS.

The app loads sample `.txt` files from the `documents` folder, creates embeddings using `all-MiniLM-L6-v2`, stores the embeddings in FAISS, and returns the top 3 most similar text chunks for a natural language query.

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

Initialize Git, commit the project, and push it to GitHub:

```bash
git init
git add .
git commit -m "Add semantic similarity search app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace `YOUR-USERNAME` and `YOUR-REPOSITORY` with your GitHub username and repository name.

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
