🤖 Q&A Bot (RAG-based)

📌 Project Overview

This project is a Question & Answer Bot built using Retrieval-Augmented Generation (RAG).
It allows users to ask questions based on uploaded documents (PDFs), and the system returns accurate answers by retrieving relevant content.

---

🚀 Features

- 📄 Load and process multiple PDF documents
- ✂️ Smart text chunking using recursive splitting
- 🔍 Semantic search using embeddings
- 🧠 Vector database (FAISS) for fast retrieval
- 🤖 Answer generation using LLM

---

🛠️ Tech Stack

- Python
- LangChain
- Hugging Face Embeddings
- FAISS (Vector Store)
- PyPDFLoader

---

📂 Project Structure

Q-A-BOT/
│
├── app.py                # Main application
├── ingest.py            # Data processing & vector creation
├── requirements.txt     # Dependencies
├── data/                # PDF files
├── vectorstore/         # Stored embeddings
├── .gitignore

---

⚙️ Installation & Setup

1️⃣ Clone the repository

git clone https://github.com/ammu188/Q-A-BOT.git
cd Q-A-BOT

2️⃣ Create virtual environment

python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install dependencies

pip install -r requirements.txt

---

▶️ How to Run

Step 1: Process documents

python ingest.py

Step 2: Run the application

python app.py

---

🧠 How it Works

1. PDFs are loaded and split into smaller chunks
2. Text is converted into embeddings using Hugging Face
3. Embeddings are stored in FAISS vector database
4. User query is matched with relevant chunks
5. LLM generates the final answer

---

⚠️ Notes

- Do not upload ".env" file (contains sensitive keys)
- Large files like vectorstore may be excluded using ".gitignore"

---

📌 Future Improvements

- Add UI (Streamlit / Web App)
- Support more file formats (DOCX, TXT)
- Improve response accuracy

---

👤 Author

GitHub: https://github.com/ammu188

---

⭐ If you like this project, give it a star!
