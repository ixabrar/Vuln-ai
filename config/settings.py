"""
Configuration Settings for CVE Vulnerability Scanner
=====================================================

All project settings in ONE place. 
Change values here instead of modifying code files.

Author: Built together step by step!
"""

from pathlib import Path

# ============================================
# 📁 PATH SETTINGS
# ============================================

# Base directory (where this project lives)
BASE_DIR = Path(__file__).parent.parent

# Data paths
DATA_DIR = BASE_DIR / "data"
CVE_CSV_PATH = DATA_DIR / "cve_database.csv"      # Your 168K CVE database!

# Index storage (FAISS will save here)
INDEX_DIR = BASE_DIR / "index"
FAISS_INDEX_PATH = INDEX_DIR / "cve_faiss.index"
CVE_EMBEDDINGS_PATH = INDEX_DIR / "cve_embeddings.npy"

# Ensure directories exist
INDEX_DIR.mkdir(parents=True, exist_ok=True)


# ============================================
# 🤖 MODEL SETTINGS
# ============================================

# CodeBERT - For understanding SOURCE CODE
# Trained on 6M code samples from GitHub
CODEBERT_MODEL = "microsoft/codebert-base"
CODEBERT_EMBEDDING_DIM = 768  # Output vector size

# SentenceBERT - For understanding TEXT descriptions
# Fast and accurate for semantic similarity
SENTENCEBERT_MODEL = "all-MiniLM-L6-v2"
SENTENCEBERT_EMBEDDING_DIM = 384  # Output vector size


# ============================================
# 🔍 SEARCH SETTINGS
# ============================================

# Minimum similarity score to consider a match (0.0 to 1.0)
# Higher = fewer but more accurate matches
# Lower = more matches but may include false positives
SIMILARITY_THRESHOLD = 0.75  # 75% similarity minimum (increased to reduce false positives)

# Maximum number of CVE matches to return per code chunk
TOP_K_RESULTS = 10


# ============================================
# 📝 CODE CHUNKING SETTINGS
# ============================================

# Maximum characters per code chunk
# CodeBERT can handle ~512 tokens, roughly 2000 chars
MAX_CHUNK_SIZE = 1500

# Overlap between chunks (to not miss patterns at boundaries)
CHUNK_OVERLAP = 200


# ============================================
# 🎨 SEVERITY COLORS (for UI)
# ============================================

SEVERITY_COLORS = {
    "CRITICAL": "#FF0000",  # Red
    "HIGH": "#FF6600",      # Orange
    "MEDIUM": "#FFCC00",    # Yellow
    "LOW": "#00CC00",       # Green
}


# ============================================
# 📊 CSV COLUMN NAMES (from your file)
# ============================================

CSV_COLUMNS = {
    "cve_id": "CVE_ID",
    "cwe": "CWE", 
    "cvss": "CVSS_Score",
    "severity": "Severity",
    "year": "Year",
    "description": "Clean_Description"
}


# ============================================
# 🖥️ API SETTINGS
# ============================================

API_HOST = "0.0.0.0"
API_PORT = 8000

# Streamlit UI
UI_PORT = 8501


# ============================================
# 💡 PRINT SETTINGS (for debugging)
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("CVE Scanner Configuration")
    print("=" * 50)
    print(f"📁 Base Directory: {BASE_DIR}")
    print(f"📄 CVE Database: {CVE_CSV_PATH}")
    print(f"   Exists: {CVE_CSV_PATH.exists()}")
    print(f"🤖 CodeBERT Model: {CODEBERT_MODEL}")
    print(f"🤖 SentenceBERT Model: {SENTENCEBERT_MODEL}")
    print(f"🔍 Similarity Threshold: {SIMILARITY_THRESHOLD}")
    print(f"📊 Top-K Results: {TOP_K_RESULTS}")
    print("=" * 50)
