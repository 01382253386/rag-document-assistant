import os
import tempfile
import streamlit as st
from dotenv import load_dotenv
from google import genai
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
import numpy as np
import faiss

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="RAG Document Assistant", page_icon="📄")
st.title("📄 RAG Document Assistant")
st.caption("Upload PDFs and ask questions. Answers come with source citations.")

if "index" not in st.session_state:
    st.session_state.index = None
    st.session_state.chunks = []

def get_embedding(text):
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )
    return result.embeddings[0].values

uploaded_files = st.file_uploader("Upload PDF documents", type=["pdf"], accept_multiple_files=True)

if uploaded_files:
    with st.spinner("Processing documents..."):
        all_docs = []
        for uploaded_file in uploaded_files:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                tmp.write(uploaded_file.read())
                tmp_path = tmp.name
            loader = PyPDFLoader(tmp_path)
            docs = loader.load()
            all_docs.extend(docs)

        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = splitter.split_documents(all_docs)

        if not chunks:
            st.error("❌ Could not extract text from this PDF. Try a text-based PDF.")
        else:
            texts = [c.page_content for c in chunks]
            embeddings = [get_embedding(t) for t in texts]
            dim = len(embeddings[0])
            index = faiss.IndexFlatL2(dim)
            index.add(np.array(embeddings, dtype="float32"))
            st.session_state.index = index
            st.session_state.chunks = chunks
            st.success(f"✅ {len(chunks)} chunks from {len(uploaded_files)} document(s). Ask below.")

if st.session_state.index is not None:
    question = st.text_input("Ask a question about your documents:")
    if question:
        with st.spinner("Searching..."):
            q_embedding = np.array([get_embedding(question)], dtype="float32")
            D, I = st.session_state.index.search(q_embedding, k=3)
            top_chunks = [st.session_state.chunks[i] for i in I[0]]
            context = "\n\n".join([c.page_content for c in top_chunks])
            prompt = f"""Answer the question based only on the context below.

Context:
{context}

Question: {question}

Answer:"""
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt
            )
            st.markdown("### Answer")
            st.write(response.text)
            st.markdown("### Sources")
            for doc in top_chunks:
                st.info(f"📄 Page {doc.metadata.get('page', '?')} — {doc.metadata.get('source', 'document')}")