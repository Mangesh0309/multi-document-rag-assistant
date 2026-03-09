# 📚 Multi-Document Research Assistant (RAG System)

An **AI-powered research assistant** that allows users to upload multiple research papers (PDFs) and ask questions about them.
The system uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant sections from documents and generate answers with **source citations**.

This project demonstrates how modern AI systems combine **vector databases, embeddings, and LLMs** to build intelligent knowledge assistants.

---

# 🚀 Features

• Upload and process **multiple research papers (PDFs)**
• **Semantic search** across all uploaded documents
• **Retrieval-Augmented Generation (RAG)** pipeline
• **Cross-document reasoning** for answering questions
• **Source citations with page numbers**
• **Vector search using ChromaDB**
• **Cross-encoder reranking for better retrieval accuracy**
• **FastAPI backend** for scalable API access
• **Streamlit UI** for an interactive user interface

---

# 🧠 How It Works

The system follows a **RAG architecture**:

1. User uploads research papers (PDFs)
2. Text is extracted from PDFs
3. Documents are split into smaller chunks
4. Chunks are converted into **vector embeddings**
5. Embeddings are stored in a **vector database (ChromaDB)**
6. User question is embedded and matched against stored vectors
7. Relevant chunks are retrieved and **reranked using a cross-encoder model**
8. Context is passed to an **LLM (FLAN-T5)** to generate an answer
9. The system returns the **answer along with source citations**

---

# 🏗 System Architecture

![Architecture](assets/architecture.png)

```
User
 │
 ▼
Streamlit UI
 │
 ▼
FastAPI Backend
 │
 ▼
RAG Pipeline
 │
 ├── PDF Loader
 ├── Text Chunking
 ├── Embedding Model
 ├── Vector Database (Chroma)
 ├── Retriever
 ├── Reranker
 │
 ▼
LLM Generator (FLAN-T5)
 │
 ▼
Answer + Source Citations
```

---

# 🖥 User Interface

![UI Screenshot](assets/ui.png)

The Streamlit interface allows users to:

• Upload research papers
• Process documents into the vector database
• Ask questions about the papers
• View answers with sources

---

# 🛠 Tech Stack

### Programming Language

Python

### AI / Machine Learning

* Sentence Transformers (Embeddings)
* HuggingFace Transformers
* FLAN-T5 (LLM)
* Cross-Encoder Reranker

### Vector Database

ChromaDB

### Frameworks

* FastAPI
* Streamlit

### Document Processing

* LangChain
* PyPDF

---

# 📂 Project Structure

```
multi_document_research_assistant/
│
├── app/
│   ├── api/
│   │   └── routes.py
│   │
│   ├── core/
│   │   └── embeddings.py
│   │
│   ├── ingestion/
│   │   ├── pdf_loader.py
│   │   ├── chunking.py
│   │   └── pipeline.py
│   │
│   ├── retrieval/
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   └── reranker.py
│   │
│   ├── rag/
│   │   ├── prompt.py
│   │   └── generator.py
│   │
│   └── main.py
│
├── ui/
│   └── streamlit_app.py
│
├── tests/
│   ├── test_loader.py
│   ├── test_vector_store.py
│   ├── test_retrieval.py
│   └── test_rag.py
│
├── assets/
│   ├── architecture.png
│   └── ui.png
│
├── data/
│   ├── raw_pdfs/
│   └── vector_store/
│
├── ingest.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

Clone the repository:

```
git clone https://github.com/yourusername/multi-document-rag-assistant.git
cd multi-document-rag-assistant
```

Create a virtual environment:

```
python -m venv venv
```

Activate environment:

Windows

```
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

# 📥 Ingest Documents

Place your research papers inside:

```
data/raw_pdfs/
```

Then run:

```
python ingest.py
```

This will:

• Extract text
• Chunk documents
• Generate embeddings
• Store vectors in ChromaDB

---

# ▶ Running the Application

### Start FastAPI Backend

```
uvicorn app.main:app --reload
```

API Documentation will be available at:

```
http://127.0.0.1:8000/docs
```

---

### Start Streamlit UI

```
streamlit run ui/streamlit_app.py
```

Open in browser:

```
http://localhost:8501
```

---

# 💬 Example Questions

You can ask questions such as:

• What machine learning models were used in the papers?
• Compare the approaches used in these studies.
• What are the key findings of the research?
• Which model achieved the best performance?

---

# 📊 Future Improvements

Possible enhancements for the system:

• Chat history / conversational memory
• Hybrid search (BM25 + vector search)
• Document viewer with highlighted citations
• GPU acceleration for faster embeddings
• Deploying using Docker

---

# 👨‍💻 Author

**Mangesh Madhav Bhure**
B.E. Computer Engineering
Modern Education Society's College of Engineering, Pune

GitHub: https://github.com/Mangesh0309

---

# ⭐ If You Found This Project Useful

Consider giving the repository a **star ⭐ on GitHub**.

Future Improvements:
- Integration with LangChain framework
- Support for larger LLM models
- Improved document indexing
