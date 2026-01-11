# Setup & Indexing Guide for Vuln-AI

## For New Cloners: How to Build the Index

When you clone this repository, the FAISS index files are **not included** because they're too large (500+ MB). Here's how to recreate them:

### Prerequisites

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ixabrar/Vuln-ai.git
   cd Vuln-ai
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Step 1: Get the CVE Database

### Option A: Use Existing Database (Recommended)
If you have the `cve_database.csv` file (from the original project maintainer):
- Place it in: `data/cve_database.csv`
- The CSV should have columns: `CVE_ID`, `CWE`, `CVSS_Score`, `Severity`, `Year`, `Clean_Description`

### Option B: Build from Public NVD Data
You can download CVE data from:
- **National Vulnerability Database (NVD):** https://nvd.nist.gov/vuln/data-feeds
- **GitHub CVE Datasets:** Search for "cve-database" on GitHub
- Process the JSON/CSV files and ensure they match the required format

### Database Format
Your CSV should look like:
```
CVE_ID,CWE,CVSS_Score,Severity,Year,Clean_Description
CVE-2021-44228,CWE-94,10.0,CRITICAL,2021,"Apache Log4j2 JNDI features..."
CVE-2021-3129,CWE-94,9.8,CRITICAL,2021,"Laravel framework vulnerability..."
```

---

## Step 2: Build the FAISS Index

### Quick Start - Run the Build Script
```bash
python build_index.py
```

This script will:
1. ✅ Load the CVE database from `data/cve_database.csv`
2. ✅ Generate SentenceBERT embeddings for all descriptions
3. ✅ Create the FAISS index for fast similarity search
4. ✅ Save to `index/` directory

### What Gets Created
After running `build_index.py`, you'll have:
- `index/cve_faiss.index` - FAISS index (for searching)
- `index/cve_embeddings.npy` - NumPy array of embeddings
- `index/cve_faiss.meta` - Metadata file (already in repo)

### Manual Building (if needed)
If you prefer to build manually:

```python
from src.database.cve_loader import CVELoader
from src.embeddings.sentencebert import SentenceBERT
from src.database.faiss_index import FAISSIndex
from pathlib import Path

# 1. Load CVE database
loader = CVELoader()
df = loader.load()
descriptions = loader.get_descriptions()

# 2. Generate embeddings
embedder = SentenceBERT()
embeddings = embedder.embed_batch(descriptions)

# 3. Create FAISS index
index = FAISSIndex(dimension=384, mode='text')
index.build(embeddings)
index.save(Path("index/cve_faiss.index"))

print("✅ Index built successfully!")
```

---

## Step 3: Verify Installation

Run the verification script:
```bash
python verify_setup.py
```

This checks:
- ✅ All required packages installed
- ✅ CVE database loaded
- ✅ FAISS index working
- ✅ Can perform test search

---

## Running the Application

### Option 1: API Server
```bash
python -m uvicorn src.api.main:app --reload
```
Then visit: http://localhost:8000/docs

### Option 2: Web UI (Streamlit)
```bash
streamlit run ui/streamlit_app.py
```

---

## Troubleshooting

### Error: "cve_database.csv not found"
- **Solution:** Place the CSV file in `data/cve_database.csv`
- Verify the path in `config/settings.py`

### Error: "CUDA out of memory"
- **Solution:** The embedding generation is using too much GPU memory
- Reduce batch size in `src/embeddings/sentencebert.py`:
  ```python
  BATCH_SIZE = 32  # Reduce from 64
  ```

### Error: "ModuleNotFoundError: faiss"
- **Solution:** Install faiss-cpu
  ```bash
  pip install faiss-cpu
  ```
- Or for GPU: `pip install faiss-gpu`

### Slow Index Building
- **Expected:** Building index for 168K CVEs takes 5-15 minutes
- This is normal - embedding generation is I/O intensive
- You can monitor progress in the console

### Index Won't Load
- **Solution:** Rebuild the index:
  ```bash
  rm -rf index/*
  python build_index.py
  ```

---

## Architecture

```
CVE Database (CSV)
      ↓
   CVELoader
      ↓
  Descriptions (text)
      ↓
 SentenceBERT Embeddings (384-dim vectors)
      ↓
   FAISSIndex
      ↓
  Fast Vector Search
```

For **code-based scanning**, we also use:
```
Source Code (strings/text)
      ↓
  CodeBERT Embeddings (768-dim vectors)
      ↓
  Cross-embed Semantic Matching
```

---

## For Developers

### Changing Embedding Models
Edit `config/settings.py`:
```python
SENTENCEBERT_MODEL = "all-MiniLM-L6-v2"      # Current: fast & accurate
# SENTENCEBERT_MODEL = "all-mpnet-base-v2"   # Slower but more accurate
# SENTENCEBERT_MODEL = "multi-qa-MiniLM-L6-cos-v1"  # For QA tasks
```

### Changing FAISS Index Type
Edit `src/database/faiss_index.py`:
```python
# Current: IndexFlatIP (inner product - fast)
# self.index = faiss.IndexFlatIP(self.dimension)

# For hierarchical search (huge datasets):
# self.index = faiss.IndexIVFFlat(...)

# For HNSW (graph-based, very fast):
# self.index = faiss.IndexHNSWFlat(...)
```

---

## File Sizes (Approximate)

- `cve_database.csv`: 60-100 MB (depends on CVE count)
- `cve_embeddings.npy`: 250 MB (168K CVEs × 384 dimensions × 4 bytes)
- `cve_faiss.index`: 250 MB (FAISS index structure)

**Total:** ~500-700 MB (not stored in git, need to build locally)

---

## Next Steps

1. ✅ Clone repository
2. ✅ Install dependencies
3. ✅ Get CVE database
4. ✅ Run `build_index.py`
5. ✅ Start using the application!

Questions? Check the documentation in `SEMANTIC_SEARCH.md` and `ARCHITECTURE.md`
