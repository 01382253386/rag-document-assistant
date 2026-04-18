# 📄 RAG Document Assistant

An end-to-end Retrieval-Augmented Generation (RAG) pipeline that lets you upload PDF documents and ask questions in natural language. Answers are grounded in your documents with source citations.

---

## 🎯 Problem It Solves

Organizations sit on hundreds of PDFs — policies, guides, reports — but finding specific answers means reading everything manually. This tool turns any document collection into a searchable, conversational knowledge base.

---

## ✨ Features

- Upload single or multiple PDF documents
- Automatic text extraction and chunking
- Semantic search using Gemini Embedding
- Answers grounded in document content only (no hallucination)
- Source citations with page numbers for every answer
- Handles image-based PDFs gracefully with clear error messages

---

## 🏗️ Architecture
---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit |
| Embeddings | Google Gemini Embedding |
| Vector Store | FAISS (Facebook AI) |
| LLM | Google Gemini 2.0 Flash |
| PDF Loader | LangChain PyPDFLoader |
| Environment | Python 3.13 |

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/01382253386/rag-document-assistant.git
cd rag-document-assistant
```

### 2. Install dependencies
```bash
pip install streamlit langchain-community langchain-text-splitters google-genai faiss-cpu pypdf python-dotenv
```

### 3. Set up your API key
Create a `.env` file in the root folder:
Get a free key at: https://aistudio.google.com/apikey

### 4. Run the app
```bash
streamlit run src/app.py
```

---

## 💡 How to Use

1. Open the app in your browser
2. Upload one or more PDF files
3. Wait for processing (shows chunk count when ready)
4. Type your question in the text box
5. Get an answer with source page references

---

## 📁 Project Structure
---

## ⚠️ Limitations

- Image-based PDFs (scanned documents) are not supported — text-based PDFs only
- Free Gemini API tier has daily rate limits
- Large documents (500+ pages) may be slow to process

---

## 🔮 Roadmap

- [ ] Support for DOCX and TXT files
- [ ] Persistent vector store (save and reload index)
- [ ] Multi-user support with session management
- [ ] Deployed demo on Hugging Face Spaces

---

## 👤 Author

**Saurabh Dhuliya**
AI Systems Builder | Founder @ Selfune AI
[LinkedIn](https://linkedin.com/in/saurabhdhuliya-808769305) | [GitHub](https://github.com/01382253386)