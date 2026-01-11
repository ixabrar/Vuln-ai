#!/usr/bin/env python
"""
Verify Setup - Check if Vuln-AI is properly installed
======================================================

This script verifies that all components are installed and working.

Usage:
    python verify_setup.py

Author: Vuln-AI
"""

import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent))


def check_package(package_name, import_name=None):
    """Check if a package is installed."""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        print(f"  ✅ {package_name}")
        return True
    except ImportError:
        print(f"  ❌ {package_name} - MISSING")
        return False


def check_files():
    """Check if required files exist."""
    print("\n📁 Checking Files...")
    print("-" * 60)
    
    files = {
        "CVE Database": Path("data/cve_database.csv"),
        "FAISS Index": Path("index/cve_faiss.index"),
        "Embeddings": Path("index/cve_embeddings.npy"),
        "FAISS Metadata": Path("index/cve_faiss.meta"),
    }
    
    results = {}
    for name, path in files.items():
        exists = path.exists()
        status = "✅" if exists else "❌"
        size = ""
        if exists and path.is_file():
            size_bytes = path.stat().st_size
            if size_bytes > 1e9:
                size = f" ({size_bytes/1e9:.2f} GB)"
            elif size_bytes > 1e6:
                size = f" ({size_bytes/1e6:.2f} MB)"
            else:
                size = f" ({size_bytes/1e3:.2f} KB)"
        print(f"  {status} {name:<20} {size}")
        results[name] = exists
    
    return results


def check_models():
    """Check if models can be loaded."""
    print("\n🤖 Checking Models...")
    print("-" * 60)
    
    try:
        print("  ⏳ Loading SentenceBERT model...")
        from src.embeddings.sentencebert import SentenceBERT
        embedder = SentenceBERT()
        print("  ✅ SentenceBERT loaded successfully")
    except Exception as e:
        print(f"  ❌ SentenceBERT failed: {e}")
        return False
    
    return True


def check_index():
    """Check if FAISS index works."""
    print("\n🔍 Checking FAISS Index...")
    print("-" * 60)
    
    try:
        from src.database.faiss_index import FAISSIndex
        import numpy as np
        
        index_path = Path("index/cve_faiss.index")
        if not index_path.exists():
            print("  ⚠️  FAISS index not found - run 'python build_index.py'")
            return False
        
        print("  ⏳ Loading FAISS index...")
        index = FAISSIndex(dimension=384, mode='text')
        index.load(str(index_path))
        print(f"  ✅ FAISS index loaded ({index.num_vectors:,} vectors)")
        
        # Test search
        print("  ⏳ Testing search...")
        test_query = np.random.randn(1, 384).astype(np.float32)
        results = index.search(test_query, k=5)
        print(f"  ✅ Search works (found {len(results[1])} results)")
        
        return True
    except Exception as e:
        print(f"  ❌ FAISS index failed: {e}")
        return False


def main():
    """Main verification."""
    print("\n" + "="*60)
    print("🔍 Vuln-AI Setup Verification")
    print("="*60)
    
    # Check Python version
    print(f"\n🐍 Python: {sys.version.split()[0]}")
    
    # Check packages
    print("\n📦 Checking Required Packages...")
    print("-" * 60)
    
    packages = [
        ("pandas", "pandas"),
        ("numpy", "numpy"),
        ("PyTorch", "torch"),
        ("Transformers", "transformers"),
        ("SentenceTransformers", "sentence_transformers"),
        ("FAISS", "faiss"),
        ("FastAPI", "fastapi"),
        ("Streamlit", "streamlit"),
    ]
    
    all_packages_ok = all(check_package(name, imp) for name, imp in packages)
    
    # Check files
    files_ok = check_files()
    
    # Check models
    models_ok = check_models()
    
    # Check index
    index_ok = check_index()
    
    # Summary
    print("\n" + "="*60)
    print("📊 Verification Summary")
    print("="*60)
    
    if not files_ok["CVE Database"]:
        print("\n⚠️  Setup Issues Found:")
        print("  1. CVE Database not found at data/cve_database.csv")
        print("     → Download the CVE database and place it there")
    
    if not files_ok["FAISS Index"] or not files_ok["Embeddings"]:
        print("\n⚠️  Index files missing:")
        print("  → Run: python build_index.py")
    
    if all_packages_ok and models_ok and index_ok:
        print("\n✅ All checks passed! You're ready to go!")
        print("\nNext steps:")
        print("  1. API:     python -m uvicorn src.api.main:app --reload")
        print("  2. Web UI:  streamlit run ui/streamlit_app.py")
    else:
        print("\n❌ Some checks failed. See above for details.")
        print("\nTo fix:")
        print("  1. Install missing packages: pip install -r requirements.txt")
        print("  2. Build index: python build_index.py")
        sys.exit(1)


if __name__ == '__main__':
    main()
