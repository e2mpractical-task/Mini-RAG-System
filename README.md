# Mini RAG: Document Retrieval & Answer Generator

A lightweight, local **Retrieval-Augmented Generation (RAG)** system built with Python. This system indexes local text documents and uses statistical matching to provide accurate, source-backed answers to natural language questions without the use of external APIs or Large Language Models (LLMs).

## 🚀 Quick Start

### 1. Prerequisites

Ensure you have **Python 3.10+** installed.

### 2. Install Dependencies

Install the required numerical and machine learning libraries:

```bash
pip install scikit-learn numpy

```

### 3. Initialize Documents

Run the setup script to generate the `docs/` folder and the 5 required test documents:

```bash
python setup_docs.py

```

### 4. Run the Evaluation

Execute the test script to run the 5 mandatory queries and see the RAG system in action:

```bash
python test_script.py

```

---

## 🛠️ Architecture & Decisions

### **1. Text Processing & Indexing**

The system uses `TfidfVectorizer` to convert raw text into a frequency-based vector space.

* **Normalization:** All text is lowercased, and punctuation is removed to ensure high-fidelity matching.
* **TF-IDF Logic:** This allows the system to identify "unique" words (like *UltraBlend* or *SafeGrill*) as more important than common words (like *the* or *is*).

### **2. Strict Retrieval Guardrails (Accuracy)**

To prevent "hallucinations" or subject-mismatch (e.g., answering "Apple" questions with "Blender" data), the system implements two layers of validation:

* **Cosine Similarity Score:** Measures the mathematical closeness of the query to the document.
* **Subject Validation (Match Ratio):** A strict keyword filter ensures that at least **70% of the unique nouns** in the user's question actually appear in the document. If the subject (e.g., *iPhone*) is missing, the system refuses to answer.

### **3. Deterministic Answer Generation**

Since this system does not use a generative LLM, it uses **Smart Extractive Synthesis**:

1. It identifies the top-ranked document.
2. It breaks the document into sentences.
3. It selects the specific sentence with the highest keyword overlap with the user's query.

---

## 📊 Evaluation Queries

The system is pre-configured to handle and validate the following queries:

1. **Warranty Info:** "What is the warranty for UltraBlend 3000?"
2. **Maintenance:** "How do I schedule maintenance for UltraBlend 3000?"
3. **HR Policy:** "How many paid leaves do employees get?"
4. **Refunds:** "How long do returns take to process refunds?"
5. **Safety Features:** "Does SafeGrill have auto-shutoff?"

---

## 📁 File Structure

* `rag_system.py`: The core engine (Preprocessing, Indexing, Retrieval, and Extraction logic).
* `setup_docs.py`: Utility to generate the dummy document database.
* `test_script.py`: The evaluation suite that runs queries and outputs debug info.
* `requirements.txt`: Project dependencies.
* `docs/`: Data storage (generated at runtime).

---

## ⚠️ Limitations

* **Exact Matches:** Relies on word frequency; does not understand synonyms unless manually mapped.
* **Passage Size:** Optimized for short-to-medium length `.txt` files.

---
