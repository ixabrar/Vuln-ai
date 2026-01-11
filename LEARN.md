# 📚 Complete Learning Guide: AI-Assisted CVE Vulnerability Detection System

> **🚀 We are building this project from scratch, phase by phase!**
> 
> See [ARCHITECTURE.md](ARCHITECTURE.md) for the build plan and function documentation.

---

## 🏗️ BUILD PROGRESS (Updated: Phase 7 Complete - ALL DONE! 🎉)

| Phase | Status | Files Created | What We Tested |
|-------|--------|---------------|----------------|
| 1. Config & Setup | ✅ Done | `config/settings.py`, `requirements.txt` | Settings load correctly |
| 2. Code Chunker | ✅ Done | `src/chunker/code_chunker.py` | Found 4 chunks in test code |
| 3. CodeBERT | ✅ Done | `src/embeddings/codebert.py` | 768-dim embeddings, similarity 0.998 |
| 4. CVE Loader + FAISS | ✅ Done | `src/database/cve_loader.py`, `faiss_index.py` | Loaded 168,516 CVEs! |
| 5. SentenceBERT | ✅ Done | `src/embeddings/sentencebert.py` | 384-dim text embeddings |
| 6. Scanner Engine | ✅ Done | `src/scanner/vulnerability_scanner.py` | Found SQL injection, command injection! |
| 7. API & UI | ✅ Done | `src/api/main.py`, `ui/streamlit_app.py` | REST API + Web UI |

---

## 🚀 HOW TO USE THE SCANNER

### Option 1: Streamlit Web UI (Easiest!)
```bash
streamlit run ui/streamlit_app.py
```
Then open: http://localhost:8501

### Option 2: FastAPI REST API
```bash
uvicorn src.api.main:app --reload --port 8000
```
Then open: http://localhost:8000/docs

### Option 3: Python Code
```python
from src.scanner.vulnerability_scanner import VulnerabilityScanner

scanner = VulnerabilityScanner()
scanner.initialize()

result = scanner.scan(your_code)
for match in result.matches:
    print(f"{match.cve_id}: {match.similarity_score:.2%}")
```

---

### 📊 Your CVE Database Stats:
- **Total CVEs:** 168,516 entries
- **Years covered:** 2019 - 2026
- **Severity breakdown:**
  - MEDIUM: 79,544
  - HIGH: 62,583
  - CRITICAL: 19,451
  - LOW: 6,938
- **SQL Injection (CWE-89):** 9,178 CVEs

---

## 🧠 WHAT EACH PHASE DOES (Simple Explanations)

### **Phase 1: Config & Settings** ✅
**File:** `config/settings.py`

**What it does:** 
- Stores all the "settings" for our project in ONE place
- Like a control panel - if we want to change something, we change it here

**Example settings:**
```python
CVE_CSV_PATH = "data/cve_database.csv"  # Where is the CVE database?
CODEBERT_MODEL = "microsoft/codebert-base"  # Which AI for code?
TOP_K_RESULTS = 10  # How many results to show?
```

---

### **Phase 2: Code Chunker** ✅
**File:** `src/chunker/code_chunker.py`

**What it does:**
- Takes your code and **splits it into pieces**
- Why? Because analyzing small pieces is more accurate than analyzing a huge file

**Example:**
```python
# Your code has:
def login():        # → Chunk 1: login function
    ...
    
class User:         # → Chunk 2: User class
    ...
    
def logout():       # → Chunk 3: logout function
    ...
```
The chunker finds these 3 separate pieces automatically!

---

### **Phase 3: CodeBERT** ✅
**File:** `src/embeddings/codebert.py`

**What it does:**
- Converts **code** into **numbers** (vectors)
- Why? Computers can't compare text directly, but they CAN compare numbers!

**Example:**
```
Your code: "SELECT * FROM users WHERE id=" + user_input
                    ↓ CodeBERT ↓
Numbers: [0.23, -0.45, 0.87, ...] (768 numbers)
```
These numbers capture the **meaning** of the code!

---

### **Phase 4: CVE Loader + FAISS** ✅
**Files:** `src/database/cve_loader.py` and `src/database/faiss_index.py`

**CVE Loader - What it does:**
- Reads your CSV file with 168,516 real vulnerabilities
- Each CVE has: ID, CWE type, severity, description

**FAISS Index - What it does:**
- Creates a **search engine** for finding similar things FAST
- Like Google, but for vulnerability descriptions
- Searches 168K CVEs in milliseconds!

---

### **Phase 5: SentenceBERT** ✅
**File:** `src/embeddings/sentencebert.py`

**What it does:**
- Converts **text descriptions** into **numbers** (like CodeBERT but for English)
- Used to compare your code patterns against CVE descriptions

**Example:**
```
CVE: "SQL injection allows attackers to execute commands"
                    ↓ SentenceBERT ↓
Numbers: [0.12, 0.56, -0.33, ...] (384 numbers)
```

**Test result:** Two SQL injection descriptions had 0.62 similarity (highest match!)

---

### **Phase 6: Scanner Engine** 🔄 NEXT
**File:** `src/scanner/vulnerability_scanner.py`

**What it will do:**
- Connects ALL the pieces together
- The "brain" that runs the whole scan

---

### **Phase 7: API & UI** ⏳ PENDING
**Files:** `src/api/main.py` and `ui/streamlit_app.py`

**What it will do:**
- Web interface so you can paste code and see results
- REST API for integration with other tools

---

## 🔄 HOW IT ALL WORKS TOGETHER (The Flow)

```
YOUR CODE
    ↓
[Code Chunker] → Splits into pieces
    ↓
[CodeBERT] → Converts code to numbers
    ↓
[FAISS Search] → Finds similar CVE descriptions
    ↓
[SentenceBERT] → Explains WHY it matched
    ↓
RESULTS: "Your code matches CVE-2021-1234 (SQL Injection) - 85% similar"
```

---

Welcome! This comprehensive guide will teach you everything about this project - from basic concepts to advanced customization. By the end, you'll fully understand how the system works and be able to modify it confidently.

---

## 📑 Table of Contents

1. [What is This Project?](#1-what-is-this-project)
2. [Core Concepts You Need to Know](#2-core-concepts-you-need-to-know)
3. [Project Architecture Overview](#3-project-architecture-overview)
4. [Complete File Structure Explained](#4-complete-file-structure-explained)
5. [Deep Dive: How Each Module Works](#5-deep-dive-how-each-module-works)
6. [Data Flow: Step-by-Step Analysis](#6-data-flow-step-by-step-analysis)
7. [Setting Up the Project](#7-setting-up-the-project)
8. [Using the System](#8-using-the-system)
9. [Customization Guide](#9-customization-guide)
10. [Advanced Topics](#10-advanced-topics)
11. [Troubleshooting](#11-troubleshooting)
12. [Glossary](#12-glossary)

---

## 1. What is This Project?

### 🎯 Purpose
This is an **AI-powered static code vulnerability scanner** that helps developers identify security issues in their code by:
- Analyzing code patterns that match known vulnerabilities
- Comparing code against a database of known CVEs (Common Vulnerabilities and Exposures)
- Using AI embeddings to find semantically similar vulnerabilities

### 🔑 Key Point
This tool performs **STATIC analysis only** - it reads code as TEXT, never executes it. It's like a smart spell-checker for security issues.

### 🏆 What Makes It Special
| Feature | Description |
|---------|-------------|
| **Hybrid Approach** | Combines rule-based pattern matching + AI semantic search |
| **CWE Hinting** | First narrows down vulnerability types using patterns |
| **CVE Matching** | Then searches for similar known vulnerabilities |
| **Multiple Interfaces** | REST API + Web UI (Streamlit) |

---

## 2. Core Concepts You Need to Know

### 🔐 CVE (Common Vulnerabilities and Exposures)
- A **unique identifier** for security vulnerabilities
- Format: `CVE-YEAR-NUMBER` (e.g., CVE-2024-12345)
- Contains description, severity score, affected products
- Maintained by MITRE and NVD (National Vulnerability Database)

**Example CVE Entry:**
```
CVE-2021-44228 (Log4Shell)
- Description: Remote code execution in Apache Log4j
- CVSS Score: 10.0 (Critical)
- CWE: CWE-502 (Deserialization)
```

### 🏷️ CWE (Common Weakness Enumeration)
- **Categories** of vulnerability types
- Format: `CWE-NUMBER` (e.g., CWE-89)
- Describes the weakness, not specific instances

**Common CWEs in this project:**
| CWE ID | Name | Example |
|--------|------|---------|
| CWE-89 | SQL Injection | `"SELECT * FROM users WHERE id=" + user_id` |
| CWE-79 | XSS | `innerHTML = userInput` |
| CWE-94 | Code Injection | `eval(user_input)` |
| CWE-120 | Buffer Overflow | `strcpy(buf, input)` |
| CWE-798 | Hardcoded Credentials | `password = "admin123"` |

### 📊 CVSS (Common Vulnerability Scoring System)
- Severity score from **0.0 to 10.0**
- Used to prioritize vulnerabilities

| Score Range | Severity | Color |
|-------------|----------|-------|
| 0.0 | None | ⚪ |
| 0.1 - 3.9 | Low | 🔵 |
| 4.0 - 6.9 | Medium | 🟡 |
| 7.0 - 8.9 | High | 🟠 |
| 9.0 - 10.0 | Critical | 🔴 |

### 🧠 Embeddings (AI Concept)
- A way to convert **text into numbers** (vectors)
- Similar text = similar numbers
- Enables "semantic search" (searching by meaning)

**Visual Example:**
```
"SQL injection attack"     → [0.2, 0.8, 0.1, ...]
"Database query exploit"   → [0.21, 0.79, 0.12, ...]  ← Similar!
"Buffer overflow crash"    → [0.9, 0.1, 0.3, ...]     ← Different
```

### 🔍 FAISS (Facebook AI Similarity Search)
- A library for **fast similarity search** in large datasets
- Given a vector, finds the most similar vectors
- Can search millions of vectors in milliseconds

---

## 3. Project Architecture Overview

### 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INPUT                               │
│                    (Code to Analyze)                             │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     CODE CHUNKER                                 │
│    Splits code into functions, classes, blocks                   │
│    [src/analysis/code_chunker.py]                               │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                   CWE RULE ENGINE                                │
│    Pattern-based detection → Hints like "might be SQL Injection" │
│    [src/analysis/cwe_rules.py]                                  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    AI EMBEDDINGS                                 │
│    Converts code chunks to vectors using Sentence-BERT          │
│    [src/embeddings/text_embeddings.py]                          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                   FAISS VECTOR STORE                             │
│    Searches for similar CVEs (optionally filtered by CWE)       │
│    [src/vector_store/faiss_store.py]                            │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    VULNERABILITY SCANNER                         │
│    Aggregates results, calculates risk scores                    │
│    [src/scanner/vulnerability_scanner.py]                       │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      OUTPUT                                      │
│    • REST API Response (JSON)                                    │
│    • Streamlit UI (Visual Report)                                │
│    • Text/Markdown Report                                        │
└─────────────────────────────────────────────────────────────────┘
```

### 🔄 Two-Phase Detection

**Phase 1: Rule-Based CWE Hinting (Fast)**
```
Code: "cursor.execute('SELECT * FROM users WHERE id=' + user_id)"
         ↓
Pattern: Detects string concatenation in SQL
         ↓
Output: "CWE-89 (SQL Injection) - HIGH confidence"
```

**Phase 2: AI Semantic Search (Smart)**
```
Code Embedding: [0.2, 0.4, 0.1, ...]
         ↓
FAISS Search: Find similar CVE descriptions
         ↓
Output: "CVE-2019-1234 (SQL Injection in XYZ) - 85% similarity"
```

---

## 4. Complete File Structure Explained

```
CVE/
├── 📁 config/                     # Configuration files
│   ├── __init__.py
│   └── settings.py               # All settings in one place
│
├── 📁 data/                       # Data storage
│   ├── raw/                      # Downloaded NVD JSON files
│   └── processed/                # Cleaned CSV, embeddings
│
├── 📁 index/                      # FAISS index files
│   ├── cve_index.faiss           # Vector index
│   └── cve_metadata.pkl          # CVE metadata
│
├── 📁 models/                     # AI model cache
│   └── cache/                    # Downloaded model weights
│
├── 📁 scripts/                    # Setup and utility scripts
│   ├── download_nvd.py           # Downloads NVD data
│   └── setup_index.py            # Builds FAISS index
│
├── 📁 src/                        # Main source code
│   ├── 📁 analysis/              # Code analysis
│   │   ├── code_chunker.py       # Splits code into chunks
│   │   └── cwe_rules.py          # Pattern-based detection
│   │
│   ├── 📁 api/                   # REST API
│   │   ├── main.py               # FastAPI application
│   │   └── models.py             # Pydantic models
│   │
│   ├── 📁 data_processing/       # Data handling
│   │   ├── nvd_parser.py         # Parses NVD JSON
│   │   └── data_cleaner.py       # Cleans CVE data
│   │
│   ├── 📁 embeddings/            # AI embeddings
│   │   ├── text_embeddings.py    # Sentence-BERT
│   │   └── code_embeddings.py    # CodeBERT (optional)
│   │
│   ├── 📁 scanner/               # Main scanner
│   │   ├── vulnerability_scanner.py  # Core logic
│   │   └── report_generator.py       # Report formatting
│   │
│   └── 📁 vector_store/          # Vector database
│       └── faiss_store.py        # FAISS operations
│
├── 📁 tests/                      # Test files
│   ├── example_vulnerable_code.py # Sample vulnerable code
│   └── test_scanner.py            # Unit tests
│
├── 📁 ui/                         # User interface
│   └── streamlit_app.py          # Web UI
│
├── 📄 Dockerfile                  # Container definition
├── 📄 docker-compose.yml          # Multi-container setup
├── 📄 requirements.txt            # Python dependencies
├── 📄 README.md                   # Project documentation
└── 📄 .env.example                # Environment template
```

---

## 5. Deep Dive: How Each Module Works

### 5.1 Configuration (`config/settings.py`)

This file contains ALL configurable settings. Here's what each section does:

```python
# === PATH SETTINGS ===
BASE_DIR = Path(__file__).parent.parent  # Project root
DATA_DIR = BASE_DIR / "data"              # Data folder
RAW_DATA_DIR = DATA_DIR / "raw"           # NVD JSON files
PROCESSED_DATA_DIR = DATA_DIR / "processed"  # Cleaned data

# === NVD SETTINGS ===
NVD_YEARS = list(range(2019, 2027))  # Years to download
# Change this to get more/fewer CVEs

# === MODEL SETTINGS ===
SENTENCE_BERT_MODEL = "all-MiniLM-L6-v2"  # Fast & good
EMBEDDING_DIMENSION = 384  # Must match model output

# === ANALYSIS SETTINGS ===
TOP_K_RESULTS = 10          # How many CVEs to return
SIMILARITY_THRESHOLD = 0.3  # Minimum similarity (0-1)
MAX_CODE_CHUNK_SIZE = 512   # Max tokens per chunk
```

**🔧 To Customize:**
- Want more results? Increase `TOP_K_RESULTS`
- Getting too many false positives? Increase `SIMILARITY_THRESHOLD`
- Want older CVEs? Add years to `NVD_YEARS`

---

### 5.2 CWE Rule Engine (`src/analysis/cwe_rules.py`)

This is the **pattern-based detection** system. It uses regex to find suspicious code patterns.

**How It Works:**

```python
# Example: SQL Injection Detection
VulnerabilityPattern(
    cwe_id="CWE-89",
    cwe_name="SQL Injection",
    patterns=[
        r'execute\s*\(\s*["\'].*\+',     # execute("..." + var)
        r'execute\s*\(\s*f["\']',         # execute(f"...")
        r'\.format\s*\(.*SELECT',         # .format(...SELECT)
    ],
    keywords=["sql", "query", "execute", "SELECT"],
    context_patterns=[r'request\.', r'user_input'],
    description="SQL with potentially untrusted input"
)
```

**Understanding the Pattern Structure:**

| Field | Purpose | Example |
|-------|---------|---------|
| `patterns` | Regex patterns to match | `r'eval\s*\('` |
| `keywords` | Simple string matches | `["eval", "exec"]` |
| `context_patterns` | Additional context (boosts confidence) | `r'user.*input'` |

**Confidence Levels:**
- **HIGH**: Multiple patterns match + context patterns
- **MEDIUM**: Some patterns match
- **LOW**: Only keywords found

**🔧 To Add a New Rule:**

```python
# Add to cwe_rules.py in _initialize_patterns()
VulnerabilityPattern(
    cwe_id="CWE-XXX",
    cwe_name="Your Vulnerability Name",
    patterns=[
        r'your_regex_pattern_here',
    ],
    keywords=["keyword1", "keyword2"],
    context_patterns=[r'context_pattern'],
    description="Description of the vulnerability"
)
```

---

### 5.3 Code Chunker (`src/analysis/code_chunker.py`)

Splits code into analyzable pieces. Why? Because:
1. AI models have token limits
2. Smaller chunks = more precise analysis
3. Can pinpoint exact location of issues

**Chunk Types:**
```python
class ChunkType(Enum):
    FUNCTION = "function"  # def foo():
    CLASS = "class"        # class Bar:
    METHOD = "method"      # def method(self):
    BLOCK = "block"        # Logical blocks
    IMPORT = "import"      # Import statements
    GLOBAL = "global"      # Global code
```

**Language Detection:**
```python
# Extension-based detection
ext_map = {
    '.py': 'python',
    '.js': 'javascript',
    '.java': 'java',
    '.c': 'c',
    '.cpp': 'cpp',
    '.php': 'php',
}

# Pattern-based detection (when no filename)
if 'def ' in code and ':' in code:
    return 'python'
elif 'function' in code:
    return 'javascript'
```

**🔧 To Support a New Language:**

```python
# Add pattern to FUNCTION_PATTERNS dict
FUNCTION_PATTERNS['rust'] = re.compile(
    r'^(\s*)(?:pub\s+)?fn\s+(\w+)',
    re.MULTILINE
)
```

---

### 5.4 Text Embeddings (`src/embeddings/text_embeddings.py`)

Converts text to vectors using **Sentence-BERT**.

**How Embeddings Work:**

```python
# Example usage
embedder = TextEmbedder()

text1 = "SQL injection vulnerability"
text2 = "Database query attack"
text3 = "Memory corruption bug"

vec1 = embedder.encode_single(text1)  # [0.2, 0.8, 0.1, ...]
vec2 = embedder.encode_single(text2)  # [0.21, 0.79, 0.12, ...] ← Similar to vec1!
vec3 = embedder.encode_single(text3)  # [0.9, 0.1, 0.3, ...]   ← Different

# Cosine similarity
similarity(vec1, vec2) = 0.95  # Very similar!
similarity(vec1, vec3) = 0.23  # Not similar
```

**Key Methods:**

| Method | Purpose | When to Use |
|--------|---------|-------------|
| `encode(texts)` | Batch encode | Multiple texts |
| `encode_single(text)` | Single encode | One text |
| `compute_similarity(e1, e2)` | Compare embeddings | Checking matches |

**🔧 To Use a Different Model:**

```python
# In config/settings.py
SENTENCE_BERT_MODEL = "all-mpnet-base-v2"  # More accurate but slower
EMBEDDING_DIMENSION = 768  # Update dimension!

# Or use in code
embedder = TextEmbedder(model_name="paraphrase-multilingual-MiniLM-L12-v2")
```

---

### 5.5 FAISS Vector Store (`src/vector_store/faiss_store.py`)

The heart of similarity search. Stores and searches CVE embeddings efficiently.

**Index Types:**

| Type | Description | When to Use |
|------|-------------|-------------|
| `flat` | Exact search | < 100K vectors, highest accuracy |
| `ivf` | Approximate | 100K-1M vectors, good balance |
| `hnsw` | Fast approximate | > 1M vectors, speed priority |

**Key Operations:**

```python
# Build index
store = FAISSVectorStore(dimension=384)
store.build_index(embeddings, metadata)
store.save("index.faiss", "metadata.pkl")

# Search
store.load("index.faiss", "metadata.pkl")
results = store.search(
    query_embedding=query_vec,
    top_k=10,
    threshold=0.3,
    cwe_filter=["CWE-89"]  # Only search SQL Injection CVEs
)
```

**CWE Filtering (Smart Search):**
```
Without filter: Search ALL 200,000 CVEs
With CWE-89 filter: Search only 5,000 SQL Injection CVEs
Result: Faster + More relevant matches
```

---

### 5.6 Vulnerability Scanner (`src/scanner/vulnerability_scanner.py`)

The main orchestrator that ties everything together.

**Scan Workflow:**

```python
def scan(self, code: str) -> ScanResult:
    # Step 1: Split code into chunks
    chunks = self.chunker.chunk_code(code)
    
    # Step 2: For each chunk
    for chunk in chunks:
        # 2a: Get CWE hints (rule-based)
        cwe_hints = self.cwe_engine.analyze(chunk.content)
        
        # 2b: Generate embedding
        embedding = self.text_embedder.encode_single(chunk.content)
        
        # 2c: Search for similar CVEs
        if cwe_hints:
            # Filter by detected CWEs
            cwe_ids = [h.cwe_id for h in cwe_hints]
            results = self.vector_store.search(embedding, cwe_filter=cwe_ids)
        else:
            # Search all CVEs
            results = self.vector_store.search(embedding)
        
        # 2d: Calculate risk level
        risk = self._calculate_risk(cwe_hints, results)
        
        # 2e: Create finding
        findings.append(VulnerabilityFinding(...))
    
    return ScanResult(findings=findings, ...)
```

**Risk Level Calculation:**

```python
def _calculate_risk(self, cwe_hints, cve_matches):
    # Based on:
    # 1. CWE confidence levels
    # 2. CVE similarity scores
    # 3. CVSS severity of matched CVEs
    
    if any(h.confidence == HIGH for h in cwe_hints):
        if any(m.cvss_score >= 9.0 for m in cve_matches):
            return RiskLevel.CRITICAL
        elif any(m.cvss_score >= 7.0 for m in cve_matches):
            return RiskLevel.HIGH
    # ... more logic
```

---

### 5.7 FastAPI Backend (`src/api/main.py`)

REST API for programmatic access.

**Main Endpoints:**

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/health` | GET | Health check |
| `/scan_code` | POST | Scan code snippet |
| `/scan_file` | POST | Scan uploaded file |
| `/scan_project` | POST | Scan entire project |
| `/cwes` | GET | List supported CWEs |
| `/stats` | GET | Index statistics |

**Example API Call:**

```python
import requests

response = requests.post(
    "http://localhost:8000/scan_code",
    json={
        "code": "query = 'SELECT * FROM users WHERE id=' + user_id",
        "filename": "example.py",
        "use_cwe_filter": True,
        "top_k": 5
    }
)

result = response.json()
print(result["findings"])
```

---

### 5.8 Streamlit UI (`ui/streamlit_app.py`)

Web interface for non-programmers.

**Features:**
- Code input box with syntax highlighting
- File upload support
- Visual risk indicators (🔴🟠🟡🔵⚪)
- Expandable finding details
- Export results

**Components:**

```python
# Main sections
st.title("CVE Vulnerability Scanner")
render_disclaimer()          # Always show disclaimer

# Tabs
tab1, tab2 = st.tabs(["Scan Code", "Upload File"])

with tab1:
    code = st.text_area("Paste your code:")
    if st.button("Scan"):
        result = scan_code(code)
        render_findings(result)
```

---

## 6. Data Flow: Step-by-Step Analysis

Let's trace a complete scan from input to output.

### Example Input
```python
def get_user(user_id):
    query = "SELECT * FROM users WHERE id=" + user_id
    return db.execute(query)
```

### Step 1: Code Chunking
```
Input: Full code
Output: [
    CodeChunk(
        content="def get_user(user_id):\n    query = ...",
        chunk_type=FUNCTION,
        name="get_user",
        start_line=1,
        end_line=3
    )
]
```

### Step 2: CWE Rule Analysis
```
Patterns checked:
✅ r'execute\s*\(\s*["\'].*\+'  → MATCHES!
✅ Keyword "SELECT" found
✅ Context: String concatenation with variable

Output: CWEHint(
    cwe_id="CWE-89",
    cwe_name="SQL Injection",
    confidence=HIGH,
    matched_patterns=["execute with concatenation"],
    line_numbers=[2]
)
```

### Step 3: Embedding Generation
```
Text: "def get_user(user_id): query = SELECT * FROM users WHERE id= + user_id"
                    ↓
         Sentence-BERT Model
                    ↓
Embedding: [0.234, 0.891, 0.012, ..., 0.445]  (384 dimensions)
```

### Step 4: FAISS Search (Filtered by CWE-89)
```
Query: [0.234, 0.891, ...]
Filter: Only CWE-89 CVEs (5,234 out of 189,000)
                    ↓
Top 3 Matches:
1. CVE-2021-12345 - Similarity: 0.89 - "SQL injection in user authentication"
2. CVE-2020-67890 - Similarity: 0.82 - "SQL injection via user ID parameter"
3. CVE-2019-11111 - Similarity: 0.75 - "SQL injection in web application"
```

### Step 5: Risk Calculation
```
Inputs:
- CWE-89 with HIGH confidence
- CVE-2021-12345 has CVSS 9.8 (CRITICAL)
- Similarity score 0.89 (very high)

Output: RiskLevel.CRITICAL
```

### Step 6: Final Output
```json
{
  "disclaimer": "This is an ADVISORY tool...",
  "summary": {
    "total_chunks_analyzed": 1,
    "chunks_with_findings": 1,
    "highest_risk_level": "critical"
  },
  "findings": [{
    "chunk_name": "get_user",
    "chunk_lines": {"start": 1, "end": 3},
    "risk_level": "critical",
    "confidence_score": 0.89,
    "cwe_hints": [{
      "cwe_id": "CWE-89",
      "cwe_name": "SQL Injection",
      "confidence": "high"
    }],
    "cve_matches": [{
      "cve_id": "CVE-2021-12345",
      "similarity_score": 0.89,
      "severity": "CRITICAL"
    }]
  }]
}
```

---

## 7. Setting Up the Project

### Prerequisites
- Python 3.11 or higher
- 8GB+ RAM (for AI models)
- 5GB+ disk space (for CVE data)

### Method 1: Local Setup

```bash
# 1. Clone/navigate to project
cd CVE

# 2. Create virtual environment
python -m venv venv

# 3. Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Download NVD data (takes 10-30 minutes)
python scripts/download_nvd.py

# 6. Build the FAISS index (takes 5-15 minutes)
python scripts/setup_index.py

# 7. Start the API
uvicorn src.api.main:app --host 0.0.0.0 --port 8000

# 8. In another terminal, start the UI
streamlit run ui/streamlit_app.py
```

### Method 2: Docker Setup

```bash
# Build and run everything
docker-compose up -d

# First-time setup (build index)
docker-compose --profile setup up setup

# Access:
# - API: http://localhost:8000
# - UI:  http://localhost:8501
```

### Verify Setup

```bash
# Check API health
curl http://localhost:8000/health

# Expected response:
{
  "status": "healthy",
  "index_loaded": true,
  "cve_count": 189234
}
```

---

## 8. Using the System

### 8.1 Web Interface (Easiest)

1. Open `http://localhost:8501`
2. Paste code or upload file
3. Click "Scan"
4. Review findings

### 8.2 REST API

**Scan Code:**
```bash
curl -X POST http://localhost:8000/scan_code \
  -H "Content-Type: application/json" \
  -d '{
    "code": "eval(user_input)",
    "filename": "test.py"
  }'
```

**Scan File:**
```bash
curl -X POST http://localhost:8000/scan_file \
  -F "file=@vulnerable.py"
```

### 8.3 Python Integration

```python
from src.scanner.vulnerability_scanner import VulnerabilityScanner
from src.vector_store.faiss_store import FAISSVectorStore

# Initialize
store = FAISSVectorStore(dimension=384)
store.load("index/cve_index.faiss", "index/cve_metadata.pkl")

scanner = VulnerabilityScanner(vector_store=store)

# Scan
code = """
def login(username, password):
    query = f"SELECT * FROM users WHERE user='{username}' AND pass='{password}'"
    return db.execute(query)
"""

result = scanner.scan(code)

for finding in result.findings:
    print(f"⚠️ {finding.risk_level.value}: {finding.chunk_name}")
    for hint in finding.cwe_hints:
        print(f"   - {hint.cwe_id}: {hint.cwe_name}")
```

---

## 9. Customization Guide

### 9.1 Adding New CWE Rules

**File:** `src/analysis/cwe_rules.py`

```python
# Find _initialize_patterns() method and add:

# Example: Detecting insecure random number generation
VulnerabilityPattern(
    cwe_id="CWE-330",
    cwe_name="Insufficient Random Values",
    patterns=[
        r'\brandom\.random\s*\(',
        r'\brandom\.randint\s*\(',
        r'Math\.random\s*\(',
    ],
    keywords=["random", "rand", "seed"],
    context_patterns=[
        r'password',
        r'token',
        r'secret',
        r'crypto',
    ],
    description="Using non-cryptographic random for security purposes"
)
```

### 9.2 Changing Similarity Threshold

**File:** `config/settings.py`

```python
# Default: 0.3 (30% similarity)
SIMILARITY_THRESHOLD = 0.3

# More strict (fewer false positives, might miss some)
SIMILARITY_THRESHOLD = 0.5

# Less strict (more matches, more noise)
SIMILARITY_THRESHOLD = 0.2
```

### 9.3 Using a Better AI Model

**File:** `config/settings.py`

```python
# Options (trade-off: accuracy vs speed)

# Fast (default) - 80MB model
SENTENCE_BERT_MODEL = "all-MiniLM-L6-v2"
EMBEDDING_DIMENSION = 384

# Better accuracy - 420MB model
SENTENCE_BERT_MODEL = "all-mpnet-base-v2"
EMBEDDING_DIMENSION = 768

# Multilingual support
SENTENCE_BERT_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"
EMBEDDING_DIMENSION = 384
```

**⚠️ After changing model, rebuild the index:**
```bash
rm -rf index/*
rm data/processed/cve_embeddings.npy
python scripts/setup_index.py
```

### 9.4 Adding Support for More Languages

**File:** `src/analysis/code_chunker.py`

```python
# Add to FUNCTION_PATTERNS dict:
'rust': re.compile(
    r'^(\s*)(?:pub\s+)?(?:async\s+)?fn\s+(\w+)',
    re.MULTILINE
),

'kotlin': re.compile(
    r'^(\s*)(?:fun|suspend\s+fun)\s+(\w+)',
    re.MULTILINE
),

# Add to ext_map in detect_language():
'.rs': 'rust',
'.kt': 'kotlin',
```

### 9.5 Customizing Risk Scoring

**File:** `src/scanner/vulnerability_scanner.py`

```python
# Find _calculate_risk_level() and modify:

def _calculate_risk_level(self, ...):
    # Your custom logic
    
    # Example: Always mark hardcoded credentials as CRITICAL
    if "CWE-798" in cwe_ids:
        return RiskLevel.CRITICAL
    
    # Example: Lower risk for test files
    if "test" in chunk_name.lower():
        return RiskLevel.LOW
    
    # ... default logic
```

---

## 10. Advanced Topics

### 10.1 Understanding the FAISS Index

**Index Structure:**
```
index/
├── cve_index.faiss    # The actual vector index (binary)
└── cve_metadata.pkl   # Python pickle with CVE details
```

**Metadata format:**
```python
[
    {
        "cve_id": "CVE-2021-44228",
        "description": "Apache Log4j2 remote code execution...",
        "cwe_ids": ["CWE-502", "CWE-400"],
        "cvss_score": 10.0,
        "severity": "CRITICAL",
        "published_date": "2021-12-10",
        "references": ["https://..."]
    },
    # ... 189,000 more entries
]
```

### 10.2 Improving Detection Accuracy

**1. Add Context Patterns:**
```python
# More specific patterns reduce false positives
patterns=[
    r'execute\s*\(\s*f["\']SELECT',  # More specific
    # Instead of just r'execute\s*\('   # Too broad
]
```

**2. Use CodeBERT for Code:**
```python
# In scanner initialization
scanner = VulnerabilityScanner(
    use_codebert=True,  # Better for code semantics
)
```

**3. Combine Multiple Models:**
```python
# Ensemble approach (advanced)
score1 = sentence_bert_similarity
score2 = codebert_similarity
final_score = 0.4 * score1 + 0.6 * score2
```

### 10.3 Scaling for Large Codebases

**1. Use IVF Index:**
```python
# In config/settings.py or faiss_store.py
vector_store = FAISSVectorStore(
    dimension=384,
    index_type="ivf"  # Faster for large datasets
)
```

**2. Parallel Processing:**
```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(scanner.scan, code_files))
```

**3. Batch API Calls:**
```python
# Scan multiple files in one request
response = requests.post("/scan_project", json={
    "directory": "/path/to/project",
    "extensions": [".py", ".js"]
})
```

### 10.4 Adding New Data Sources

**Add Exploit-DB Data:**
```python
# Create new parser in src/data_processing/exploitdb_parser.py

class ExploitDBParser:
    def parse_file(self, file_path):
        # Parse exploit-db format
        yield {
            "id": exploit_id,
            "description": description,
            "cwe_ids": extracted_cwes,
            # ...
        }

# Combine with NVD data in setup_index.py
```

---

## 11. Troubleshooting

### Problem: "No FAISS index found"

**Solution:**
```bash
python scripts/download_nvd.py  # Download data first
python scripts/setup_index.py   # Build index
```

### Problem: "Out of memory" during index building

**Solution:**
```python
# In setup_index.py, reduce batch size:
embeddings = embedder.encode(
    descriptions,
    batch_size=16,  # Reduce from 64
    show_progress=True
)
```

### Problem: Too many false positives

**Solutions:**
1. Increase similarity threshold:
   ```python
   SIMILARITY_THRESHOLD = 0.5  # Up from 0.3
   ```
2. Make CWE patterns more specific
3. Filter out test/example files

### Problem: Missing vulnerabilities (false negatives)

**Solutions:**
1. Decrease similarity threshold:
   ```python
   SIMILARITY_THRESHOLD = 0.2  # Down from 0.3
   ```
2. Add more CWE patterns
3. Increase `TOP_K_RESULTS`

### Problem: Slow scanning

**Solutions:**
1. Use IVF or HNSW index
2. Disable CodeBERT (use Sentence-BERT only)
3. Reduce chunk size / overlap

### Problem: API connection refused

**Checklist:**
1. Is the API running? `uvicorn src.api.main:app --port 8000`
2. Is the port correct?
3. Check firewall settings

---

## 12. Glossary

| Term | Definition |
|------|------------|
| **CVE** | Common Vulnerabilities and Exposures - unique ID for vulnerabilities |
| **CWE** | Common Weakness Enumeration - categories of vulnerability types |
| **CVSS** | Common Vulnerability Scoring System - severity score 0-10 |
| **NVD** | National Vulnerability Database - US government CVE database |
| **FAISS** | Facebook AI Similarity Search - fast vector search library |
| **Embedding** | Numerical vector representation of text |
| **Semantic Search** | Searching by meaning, not exact keywords |
| **Sentence-BERT** | AI model that converts sentences to vectors |
| **CodeBERT** | AI model specialized for programming code |
| **Static Analysis** | Analyzing code without executing it |
| **False Positive** | Alert for something that isn't actually a vulnerability |
| **False Negative** | Missing a real vulnerability |
| **Chunk** | A piece of code (function, class, block) |
| **Cosine Similarity** | Measure of how similar two vectors are (0-1) |
| **Top-K** | The K most similar results |
| **Threshold** | Minimum score to include a result |

---

## 🎯 Quick Reference Card

### Commands
```bash
# Setup
python scripts/download_nvd.py
python scripts/setup_index.py

# Run
uvicorn src.api.main:app --port 8000
streamlit run ui/streamlit_app.py

# Docker
docker-compose up -d
docker-compose --profile setup up setup
```

### Key Files to Modify
| Goal | File |
|------|------|
| Add CWE rules | `src/analysis/cwe_rules.py` |
| Change thresholds | `config/settings.py` |
| Modify API | `src/api/main.py` |
| Change UI | `ui/streamlit_app.py` |
| Add language support | `src/analysis/code_chunker.py` |

### API Quick Reference
```bash
GET  /health          # Health check
POST /scan_code       # Scan code snippet
POST /scan_file       # Scan uploaded file
GET  /cwes            # List CWEs
GET  /stats           # Index stats
```

---

## 📝 What's Next?

1. **Set up the project** following Section 7
2. **Run a test scan** with the example code in `tests/`
3. **Try the web UI** at `http://localhost:8501`
4. **Customize** by adding your own CWE rules
5. **Integrate** into your CI/CD pipeline

---

*Happy secure coding! 🔒*

*Remember: This tool is ADVISORY only. Always have security experts review critical code.*
