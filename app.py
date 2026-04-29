import streamlit as st
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from transformers import pipeline

# ----------------------------
# Load Model (Better model)
# ----------------------------
@st.cache_resource
def load_model():
    return pipeline(
        "text2text-generation",
        model="google/flan-t5-large",   # 🔥 better than base
        max_new_tokens=150
    )

pipe = load_model()

# ----------------------------
# Load Documents
# ----------------------------
@st.cache_resource
def load_vectorstore():
    docs = []

    for file in os.listdir("data"):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(f"data/{file}")
            docs.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100
    )
    splits = splitter.split_documents(docs)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return FAISS.from_documents(splits, embeddings)

vectorstore = load_vectorstore()

# ----------------------------
# UI
# ----------------------------
st.title("📄 Document Q&A Bot")

query = st.text_input("Ask your question:")

if st.button("Ask"):
    if not query.strip():
        st.warning("Enter a question")
    else:
        with st.spinner("Thinking..."):

            docs = vectorstore.similarity_search(query, k=3)
            context = "\n".join([doc.page_content for doc in docs])

            prompt = f"""
You are a helpful assistant.

Answer the question in 1-2 clear sentences.

Context:
{context}

Question: {query}
Answer:
"""

            result = pipe(prompt)[0]["generated_text"]

            # Clean only labels (no aggressive regex)
            result = result.replace("Answer:", "").strip()

            st.success("Answer:")
            st.write(result)