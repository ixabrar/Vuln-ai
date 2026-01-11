# CVE Vulnerability Scanner - Architecture & Function Documentation

## 📋 Project Overview

This project is a **DYNAMIC AI-powered code vulnerability scanner** that:
1. Takes source code as input from user
2. Uses **CodeBERT** to chunk and embed the code
3. Searches against **CVE database (CSV file)** for potential matches
4. Uses **SentenceBERT** to explain and semantically match CVE descriptions
5. Returns **accuracy scores** and **potential vulnerabilities**

## 🔄 Dynamic Flow (How It Works)

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INPUT                                   │
│                      (Source Code)                                   │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    STEP 1: CODE CHUNKING                            │
│  Split code into meaningful pieces (functions, classes, blocks)     │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    STEP 2: CodeBERT EMBEDDING                       │
│  Convert each code chunk into a vector (768 dimensions)             │
│  CodeBERT understands code syntax and patterns                      │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    STEP 3: FAISS SIMILARITY SEARCH                  │
│  Search pre-indexed CVE embeddings for similar patterns             │
│  Returns Top-K potential CVE matches                                │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    STEP 4: SentenceBERT EXPLANATION                 │
│  For each matched CVE:                                              │
│  - Load CVE description from CSV                                    │
│  - Use SentenceBERT to compute semantic similarity                  │
│  - Explain WHY the code matches the vulnerability                   │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    STEP 5: RESULTS                                  │
│  - Accuracy/Similarity Score (0-100%)                               │
│  - CVE ID + Description                                             │
│  - Severity (CVSS Score)                                            │
│  - Explanation of vulnerability                                     │
└─────────────────────────────────────────────────────────────────────┘
```

## 🗂️ CVE Database (CSV Format)

Your CVE CSV file should have these columns:
```
cve_id,description,cwe_id,cvss_score,severity,published_date
CVE-2021-44228,"Apache Log4j2 JNDI...",CWE-502,10.0,CRITICAL,2021-12-10
CVE-2023-12345,"SQL injection in...",CWE-89,7.5,HIGH,2023-05-15
...
```

## 🏗️ Build Phases

| Phase | Component | Description |
|-------|-----------|-------------|
| 1 | **Config & Setup** | Project structure, settings, requirements |
| 2 | **Code Chunker** | Split user code into analyzable pieces |
| 3 | **CodeBERT Module** | Embed code chunks into vectors |
| 4 | **CVE Loader** | Load CSV + build FAISS index |
| 5 | **SentenceBERT Module** | Semantic matching & explanation |
| 6 | **Scanner Engine** | Orchestrate the full pipeline |
| 7 | **API & UI** | FastAPI backend + Streamlit frontend |

---

## 📁 Project Structure

```
CVE/
├── config/
│   ├── __init__.py
│   └── settings.py              # All configuration settings
├── src/
│   ├── __init__.py
│   ├── chunker/
│   │   ├── __init__.py
│   │   └── code_chunker.py      # Split code into chunks
│   ├── embeddings/
│   │   ├── __init__.py
│   │   ├── codebert.py          # CodeBERT for code embedding
│   │   └── sentencebert.py      # SentenceBERT for CVE explanation
│   ├── database/
│   │   ├── __init__.py
│   │   ├── cve_loader.py        # Load CVE from CSV
│   │   └── faiss_index.py       # FAISS vector search
│   ├── scanner/
│   │   ├── __init__.py
│   │   └── vulnerability_scanner.py  # Main scanning logic
│   └── api/
│       ├── __init__.py
│       ├── main.py              # FastAPI application
│       └── models.py            # Request/Response models
├── ui/
│   └── streamlit_app.py         # Web interface
├── data/
│   └── cve_database.csv         # Your CVE database
├── index/
│   └── cve_faiss.index          # Pre-built FAISS index
├── tests/
│   └── test_scanner.py
├── LEARN.md
├── ARCHITECTURE.md
└── requirements.txt
```

---

## 🔧 Function Documentation

### Phase 1: Config (`config/settings.py`)

| Setting | Value | Description |
|---------|-------|-------------|
| `CVE_CSV_PATH` | `data/cve_database.csv` | Path to CVE CSV file |
| `CODEBERT_MODEL` | `microsoft/codebert-base` | CodeBERT model name |
| `SENTENCEBERT_MODEL` | `all-MiniLM-L6-v2` | SentenceBERT model name |
| `SIMILARITY_THRESHOLD` | `0.65` | Minimum match score |
| `TOP_K_RESULTS` | `10` | Max CVE matches to return |

### Phase 2: Code Chunker (`src/chunker/code_chunker.py`)

| Function | Input | Output | What It Does |
|----------|-------|--------|--------------|
| `chunk_code(code, language)` | Source code string | List of CodeChunk | Splits code into functions, classes, blocks |
| `detect_language(code, filename)` | Code + optional filename | Language string | Auto-detect programming language |

### Phase 3: CodeBERT (`src/embeddings/codebert.py`)

| Function | Input | Output | What It Does |
|----------|-------|--------|--------------|
| `CodeBertEmbedder.__init__()` | - | - | Load CodeBERT model |
| `embed_code(code)` | Code string | Vector (768 dims) | Convert code to embedding |
| `embed_batch(codes)` | List of codes | Matrix of vectors | Batch embedding |

### Phase 4: CVE Loader (`src/database/cve_loader.py`)

| Function | Input | Output | What It Does |
|----------|-------|--------|--------------|
| `load_cve_csv(path)` | CSV file path | DataFrame | Load CVE database |
| `build_faiss_index(embeddings)` | Embedding matrix | FAISS index | Create searchable index |
| `search_similar(query_embedding, top_k)` | Query vector, K | List of (index, score) | Find similar CVEs |

### Phase 5: SentenceBERT (`src/embeddings/sentencebert.py`)

| Function | Input | Output | What It Does |
|----------|-------|--------|--------------|
| `SentenceBertEmbedder.__init__()` | - | - | Load SentenceBERT model |
| `embed_text(text)` | Text string | Vector (384 dims) | Convert text to embedding |
| `compute_similarity(vec1, vec2)` | Two vectors | Float (0-1) | Cosine similarity |
| `explain_match(code, cve_description)` | Code + CVE desc | Similarity + explanation | Explain why they match |

### Phase 6: Scanner (`src/scanner/vulnerability_scanner.py`)

| Function | Input | Output | What It Does |
|----------|-------|--------|--------------|
| `VulnerabilityScanner.__init__()` | - | - | Load all models & index |
| `scan(code)` | Source code | ScanResult | Full scanning pipeline |
| `_find_cve_matches(code_embedding)` | Vector | List of CVEMatch | Search FAISS index |
| `_explain_vulnerabilities(matches)` | CVE matches | Explained results | Add SentenceBERT explanations |

### Phase 7: API (`src/api/main.py`)

| Endpoint | Method | Input | Output | What It Does |
|----------|--------|-------|--------|--------------|
| `/scan` | POST | `{"code": "..."}` | ScanResult JSON | Scan code for vulnerabilities |
| `/health` | GET | - | `{"status": "ok"}` | Health check |

---

## 📊 Example Output

```json
{
  "scan_id": "abc123",
  "vulnerabilities_found": 2,
  "results": [
    {
      "chunk": "def login(username, password):\n  query = f\"SELECT * FROM users WHERE user='{username}'\"",
      "cve_id": "CVE-2023-12345",
      "cve_description": "SQL injection vulnerability allows attackers to...",
      "similarity_score": 0.87,
      "severity": "HIGH",
      "cvss_score": 7.5,
      "explanation": "The code uses string formatting in SQL query, matching SQL injection pattern"
    },
    {
      "chunk": "eval(user_input)",
      "cve_id": "CVE-2022-98765",
      "cve_description": "Code injection via eval() function...",
      "similarity_score": 0.92,
      "severity": "CRITICAL",
      "cvss_score": 9.8,
      "explanation": "Direct use of eval() with user input matches code injection vulnerability"
    }
  ]
}
```

---

## ✅ Progress Tracker

- [x] Phase 1: Config & Setup ✅ COMPLETE
  - `config/settings.py` - All paths, model names, thresholds
  - `requirements.txt` - All dependencies
  - `src/__init__.py` - Package setup
  
- [x] Phase 2: Code Chunker ✅ COMPLETE
  - `src/chunker/code_chunker.py` - Splits code into functions, classes, blocks
  - Tested: Found 4 chunks in test vulnerable code
  
- [x] Phase 3: CodeBERT Module ✅ COMPLETE
  - `src/embeddings/codebert.py` - 768-dim code embeddings
  - Model: `microsoft/codebert-base` (499MB)
  - Tested: Similarity between SQL injection codes = 0.998
  
- [x] Phase 4: CVE Loader + FAISS ✅ COMPLETE
  - `src/database/cve_loader.py` - Loads 168,516 CVEs from CSV
  - `src/database/faiss_index.py` - Fast vector similarity search
  - Database stats: 9,178 SQL Injection (CWE-89), years 2019-2026
  
- [x] Phase 5: SentenceBERT Module ✅ COMPLETE
  - `src/embeddings/sentencebert.py` - 384-dim text embeddings
  - Model: `all-MiniLM-L6-v2`
  - For CVE description matching and explanation
  
- [ ] Phase 6: Scanner Engine - IN PROGRESS
- [ ] Phase 7: API & UI

---

## 🧠 Key Design Decisions

### Why CodeBERT for Code?
- Trained on 6M code samples from GitHub
- Understands code syntax, patterns, and semantics
- Better than generic text models for code analysis

### Why SentenceBERT for Explanation?
- Optimized for semantic similarity of sentences
- Fast inference for comparing text descriptions
- Good at explaining "why" two texts are similar

### Why FAISS Index?
- Handles millions of CVE entries efficiently
- Sub-millisecond search time
- Pre-compute embeddings once, search many times

### Why Two-Step Matching?
1. **CodeBERT** finds code patterns similar to known vulnerabilities
2. **SentenceBERT** validates and explains the match using CVE descriptions
This reduces false positives and provides better explanations.

---

*This document will be updated as we build each phase.*
