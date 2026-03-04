# Semantic Search Project

This is a simple semantic search project built using Python, Sentence Transformers, and FAISS.

Instead of searching by exact keywords, this project understands the *meaning* of the sentence and finds the most similar document.

---

## What This Project Does

- Reads text documents from a file  
- Converts them into embeddings (numerical meaning representations)  
- Stores them using FAISS  
- Lets you search and returns the most similar document  

So even if the words are different, it can still find related content.

---

## Technologies Used

- Python  
- Sentence Transformers (`all-MiniLM-L6-v2`)  
- FAISS  
- NumPy  

---

## Project Structure

```
SEMANTIC_SEARCH_PROJECT/
│
├── data/
│   └── docs.txt        # Your text documents
│
├── app.py              # Main app (if using one)
├── model.py            # Embedding + FAISS logic
├── requirements.txt
└── README.md
```

---

## How It Works

1. Load documents from `data/docs.txt`
2. Convert documents into embeddings
3. Store embeddings in FAISS index
4. When you search:
   - Convert query into embedding
   - Find the closest match
   - Return the most similar document

---

## How To Run

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

If you don’t have requirements.txt, install manually:

```bash
pip install sentence-transformers faiss-cpu numpy
```

---

### 2️⃣ Add your documents

Open:

```
data/docs.txt
```

Add one sentence per line.

Example:

```
Python is a programming language.
Machine learning is a part of AI.
FAISS is used for similarity search.
```

---

### 3️⃣ Run the project

If using `model.py` directly:

```bash
python model.py
```

Or run your `app.py` if you created one.

---

## 🔎 Example Search

If you search:

```
What is artificial intelligence?
```

It might return:

```
Machine learning is a part of AI.
```

Even though the words are different — it understands the meaning.

---

## Why This Project?

This project is good for learning:

- How embeddings work  
- How semantic search works  
- How FAISS indexing works  
- Basic AI search systems  

---

## Future Improvements

- Add a web interface (Streamlit / Flask)
- Return top 3 results instead of 1
- Store documents in a database
- Deploy online

---

## Author

Built as a learning project to understand semantic search and vector databases.