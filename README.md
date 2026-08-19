# 🛡️ Production-Grade Local PDF RAG Assistant

An enterprise-ready, modular Retrieval-Augmented Generation (RAG) assistant that converts unstructured PDF files into a private, context-aware conversational web application. 

By offloading vector calculation to a **100% local embedding model** and implementing rigorous query filtering, this repository serves as a blueprint for high-speed, cost-effective, and secure document intelligence exploration.

---

## 🚀 Key Architectural Features

- **Decoupled Data Pipeline Design:** Completely isolates the initial text processing phase (`ingestion.py`) from the application query layer (`app.py`), preventing index replication and database bloating.
- **Local Embedding Vectorization Engine:** Runs Hugging Face's `all-MiniLM-L6-v2` model natively on your CPU/GPU. This guarantees zero API-call dependency for indexing and entirely shields document text from being sent over the network during database uploads.
- **Context Extraction Cleaning Loop:** Employs a custom `format_docs` stream modifier to parse raw database dictionary wrappers, feeding pure text lines into the context windows to prevent developer metadata from confusing the LLM.
- **Hallucination Shield & Off-Topic Guardrails:** Leverages dynamic prompt constraints paired with Google's **Gemini-3.6-Flash** model instance to detect out-of-domain queries (e.g., historical politics vs. loaded code/resume specs) and safely enforce "I don't know" fallbacks.
- **Server-Side Memory Caching:** Implements Streamlit's `@st.cache_resource` thread management hooks to pin the heavy LangChain execution graph (`LCEL`) into server RAM for sub-second UI responses.
- **Encrypted Local Credentials Vault:** Houses critical platform environment hashes inside a hidden, localized `.toml` security matrix instead of vulnerable clear-text script strings.

---

## 📁 Repository Structure

```text
Rag basic project/
│
├── .streamlit/             # Hidden web-framework runtime settings
│   └── secrets.toml        # Local API access vault (Blocked from GitHub)
│
├── basicrag/               # Isolated virtual environment environment
├── .env                    # System background configuration file
├── .gitignore              # Git file footprint exclusion mask
│
├── extract.py              # PyPDF extraction parser module
├── ingestion.py            # Local document chunking and vector driver
├── app.py                  # Responsive Streamlit UI web dashboard layout
└── README.md               # Complete architecture technical documentation
```

---

## 🛠️ Step-by-Step Local Deployment Guide

### 1. Prerequisite Directory Alignment
Ensure your local project directory path is properly configured inside your command terminal environment:
```bash
cd "C:\Users\venky\OneDrive\Desktop\Rag basic project"
```

### 2. Activate the Native Virtual Environment
Spawn the clean execution container sandbox loop:
```bash
# On Windows PowerShell / Command Prompt:
basicrag\Scripts\activate
```

### 3. Initialize Your Local Credentials Vault
Create a directory named `.streamlit` and add a `secrets.toml` text file inside it. Map your active Google AI Studio token cleanly:
```toml
# Inside .streamlit/secrets.toml
GOOGLE_API_KEY = "AQxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
```

### 4. Build Your Local Vector Database Matrix
Run the ingestion driver once to extract document pages, split layout structures into healthy semantic context blocks (`chunk_size=800`, `chunk_overlap=150`), and save your persistent binary vector database index:
```bash
python ingestion.py
```
*(Verify that a clean `chromadbb` cache directory automatically popups onto your desktop).*

### 5. Launch the Streamlit Graphic Browser Interface
Boot up your high-concurrency multi-threaded web application layer:
```bash
streamlit run app.py
```
### Streamlit Interface 

<img width="1257" height="777" alt="image" src="https://github.com/user-attachments/assets/9a936b02-fb71-4efa-a643-04fcc773bba7" />


## RETRIVALS BASED ON THE PROMPT
 ### RELATED PROMPT 
 <img width="1056" height="833" alt="image" src="https://github.com/user-attachments/assets/f3222113-088d-41af-8176-51f294e6f30c" />

### UNRELATED PROMPT

<img width="1104" height="663" alt="image" src="https://github.com/user-attachments/assets/446ef257-0f08-402b-9e0f-84fb33d123e6" />


---

## 📊 Technical Assembly Design Framework

The system utilizes **LangChain Expression Language (LCEL)** to route data parameters sequentially across operational system nodes:

```text
[User String Input] ──> RunnablePassthrough() ──────────────────────────┐
         │                                                              │
         ▼                                                              ▼
[Local Vector Search] ──> retriever | format_docs ──> {context} ──> {question}
                                                                        │
                                                                        ▼
                                                                [Prompt Blueprint]
                                                                        │
                                                                        ▼
[Display Web Browser UI] <── StrOutputParser() <── [Gemini-3.6-Flash] ◄─┘
```

---

## 🛡️ Security Optimization Notice
This repository is configured with a strict production `.gitignore` footprint mask. Private credentials (`.env`, `secrets.toml`) and massive local binary cache tracks (`chromadbb/`, `__pycache__/`) will always remain localized on the host machine and are blocked from leaking into public git trees.
