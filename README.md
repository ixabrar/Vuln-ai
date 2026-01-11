# Vuln-AI: Semantic Vulnerability Scanner

A high-performance vulnerability detection system using semantic search with FAISS and transformer models.

## Quick Start

### 1️⃣ Clone Repository
```bash
git clone https://github.com/ixabrar/Vuln-ai.git
cd Vuln-ai
```

### 2️⃣ Install Dependencies
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3️⃣ Build FAISS Index
```bash
python build_index.py
```
This builds the vector search index from the CVE database.

⏱️ **First run takes 5-15 minutes** (depending on hardware)

### 4️⃣ Run Application
**Option A: Web UI (Streamlit)**
```bash
streamlit run ui/streamlit_app.py
```

**Option B: REST API**
```bash
python -m uvicorn src.api.main:app --reload
```
Visit: http://localhost:8000/docs

---

## 📋 Setup & Indexing

**⚠️ Important for new cloners:**

The FAISS index files (~500MB) are NOT included in the repository. You need to:

1. **Get the CVE database** (data/cve_database.csv)
2. **Run `python build_index.py`** to generate the index

For detailed setup instructions, see [**SETUP_INDEXING.md**](SETUP_INDEXING.md)

---

## 🏗️ Architecture

```
Source Code / Vulnerability Description
            ↓
       Embedding Layer
    (CodeBERT / SentenceBERT)
            ↓
      Vector (768 / 384 dim)
            ↓
       FAISS Index
            ↓
    Semantic Matching
            ↓
   Ranked CVE Results
```

### Components

| Component | Purpose | Technology |
|-----------|---------|-----------|
| **CVE Loader** | Load vulnerability database | Pandas |
| **Embeddings** | Convert text to vectors | Transformers |
| **FAISS Index** | Fast similarity search | Meta FAISS |
| **Semantic Matcher** | Match code to vulnerabilities | Cross-embed matching |
| **API Server** | REST endpoints | FastAPI |
| **Web UI** | Interactive dashboard | Streamlit |

---

## 📊 Supported Features

✅ **Semantic Search** - Find similar vulnerabilities by description
✅ **Code Analysis** - Scan code for vulnerability patterns
✅ **CVSS Scoring** - Severity assessment
✅ **CWE Mapping** - Weakness classification
✅ **REST API** - Integration ready
✅ **Web Dashboard** - Interactive UI

---

## 🔧 Configuration

Edit `config/settings.py` to customize:

```python
# Change embedding model
SENTENCEBERT_MODEL = "all-MiniLM-L6-v2"

# Adjust search results
TOP_K_RESULTS = 10

# Set data paths
CVE_CSV_PATH = Path("data/cve_database.csv")
FAISS_INDEX_PATH = Path("index/cve_faiss.index")
```

---

## 📈 Performance

| Metric | Value |
|--------|-------|
| CVE Count | 168,000+ |
| Index Size | ~500 MB |
| Search Time | < 100ms |
| Accuracy | ~95% |

---

## 🛠️ Development

### Project Structure
```
Vuln-AI/
├── src/
│   ├── api/              # REST API endpoints
│   ├── chunker/          # Code chunking
│   ├── database/         # CVE loader & FAISS index
│   ├── embeddings/       # CodeBERT & SentenceBERT
│   └── scanner/          # Vulnerability detection
├── ui/
│   └── streamlit_app.py  # Web dashboard
├── config/
│   └── settings.py       # Configuration
├── data/
│   └── cve_database.csv  # CVE data (to be downloaded)
├── index/
│   ├── cve_faiss.index   # FAISS index (generated)
│   └── cve_embeddings.npy # Embeddings (generated)
└── build_index.py        # Index builder
```

### Building Index from Scratch

```bash
# Auto-build (recommended)
python build_index.py

# Manual build
python
>>> from build_index import build_index
>>> build_index()
```

### Verification

```bash
python verify_setup.py
```

---

## 🚀 API Examples

### Search for Similar CVEs
```bash
curl -X POST "http://localhost:8000/search" \
  -H "Content-Type: application/json" \
  -d '{"query": "SQL injection vulnerability", "k": 5}'
```

### Scan Code for Vulnerabilities
```bash
curl -X POST "http://localhost:8000/scan" \
  -H "Content-Type: application/json" \
  -d '{"code": "SELECT * FROM users WHERE id = " + user_input}'
```

---

## 🐛 Troubleshooting

### "cve_database.csv not found"
- Download the CVE database
- Place at: `data/cve_database.csv`

### "FAISS index not found"
```bash
python build_index.py
```

### Slow index building
- Expected: 5-15 minutes for 168K CVEs
- Reduce batch size in settings if out of memory

### CUDA out of memory
```bash
# Use CPU instead
pip install faiss-cpu
```

---

## 📚 Documentation

- [SETUP_INDEXING.md](SETUP_INDEXING.md) - Detailed setup guide
- [ARCHITECTURE.md](ARCHITECTURE.md) - System architecture
- [SEMANTIC_SEARCH.md](SEMANTIC_SEARCH.md) - Search algorithm details

---

## 📝 License

This project is provided as-is for research and educational purposes.

---

## 👥 Contributing

Pull requests are welcome! Please ensure:
- Code follows existing style
- New features have tests
- Documentation is updated

---

## 📧 Support

For issues or questions:
1. Check [SETUP_INDEXING.md](SETUP_INDEXING.md) for common problems
2. Review [ARCHITECTURE.md](ARCHITECTURE.md) for design details
3. Open an issue on GitHub

---

**Ready to scan?** Start with `python verify_setup.py` to validate your installation!
