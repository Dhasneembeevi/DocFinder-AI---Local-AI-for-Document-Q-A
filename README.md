# 📘 DocFinder AI — Local AI-Powered Document Assistant

**DocFinder AI** is an **offline, privacy-first AI application** that lets you **upload documents, search them semantically, and get instant answers** — all **without sending your data to the cloud**. Perfect for **resumes, research papers, contracts, or reports**, AskMyDocs makes document exploration **smart, secure, and seamless**.

---

## 🚀 Features

* 📂 Upload **PDF, DOCX, or TXT** files
* 🧩 **Intelligent document chunking** for better comprehension
* 🔎 **Semantic search** using vector embeddings (FAISS + SentenceTransformer)
* 💬 **Contextual Q&A** using a local HuggingFace QA model
* 🔒 **Offline & privacy-friendly** — no API calls, no cloud storage
* 🖥️ **Interactive UI** built with Streamlit

---

## 🧰 Tech Stack

* **Python** — core backend
* **Streamlit** — clean, interactive UI
* **SentenceTransformer (`all-MiniLM-L6-v2`)** — embedding generation
* **FAISS** — fast semantic search
* **HuggingFace QA (`distilbert-base-uncased-distilled-squad`)** — extractive question answering
* **PyPDF2 & python-docx** — document parsing

---

## ⚡ Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/askmydocs.git
cd askmydocs
```

2. **Create a virtual environment (optional but recommended)**

```bash
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

---

## 🏃‍♂️ Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

1. Upload your documents (PDF, DOCX, TXT)
2. Wait for documents to be indexed (semantic embeddings are generated)
3. Type a question in the input box
4. Click **Ask** to get answers and see the top relevant document snippets

---

## 📂 Project Structure

```
askmydocs/
│
├─ app.py               # Main Streamlit app
├─ index_docs.py        # Document reading, chunking, and FAISS indexing
├─ model.py             # Semantic search logic
├─ qa.py                # Question-answering logic
├─ requirements.txt     # Python dependencies
└─ README.md            # Project documentation
```

---

## 💡 Use Cases

* Quickly find information in large document sets
* Analyze contracts, reports, or research papers offline
* Build **private AI assistants** for your organization or personal files

---

## 📈 Screenshots

<img width="1870" height="830" alt="image" src="https://github.com/user-attachments/assets/ae97109a-1cc6-4526-b98f-fc9b0ad8bde0" />


---

## 🔧 Future Enhancements

* Add **multi-language support**
* Enable **document highlighting** of answers
* Support for **images, tables, and more file formats**
* Integrate **voice queries** for hands-free Q&A

---
