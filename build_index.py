#!/usr/bin/env python
"""
Build FAISS Index from CVE Database
====================================

This script builds the FAISS index for fast CVE similarity search.

Usage:
    python build_index.py

Steps:
1. Load CVE database from CSV
2. Generate embeddings using SentenceBERT
3. Build FAISS index
4. Save index files

Author: Vuln-AI
"""

import sys
from pathlib import Path
import argparse

# Add src to path
sys.path.append(str(Path(__file__).parent))

from src.database.cve_loader import CVELoader
from src.embeddings.sentencebert import SentenceBERT
from src.database.faiss_index import FAISSIndex
from config.settings import INDEX_DIR, CVE_CSV_PATH


def build_index(csv_path=None, batch_size=64, show_progress=True):
    """
    Build FAISS index from CVE database.
    
    Args:
        csv_path: Path to CVE CSV file (uses default if None)
        batch_size: Batch size for embedding generation
        show_progress: Show progress bars
        
    Returns:
        FAISSIndex object
    """
    
    if csv_path is None:
        csv_path = CVE_CSV_PATH
    
    print("\n" + "="*60)
    print("🚀 Building FAISS Index for CVE Database")
    print("="*60 + "\n")
    
    # Step 1: Load CVE database
    print("[1/3] Loading CVE Database...")
    print("-" * 60)
    loader = CVELoader(csv_path=csv_path)
    df = loader.load()
    descriptions = loader.get_descriptions()
    print(f"✅ Loaded {len(df):,} CVEs\n")
    
    # Step 2: Generate embeddings
    print("[2/3] Generating Embeddings...")
    print("-" * 60)
    print("⏳ This may take 5-15 minutes depending on your hardware...")
    embedder = SentenceBERT()
    embeddings = embedder.embed_batch(
        descriptions, 
        batch_size=batch_size,
        show_progress=show_progress
    )
    print(f"✅ Generated {len(embeddings):,} embeddings of shape {embeddings.shape}\n")
    
    # Step 3: Build FAISS index
    print("[3/3] Building FAISS Index...")
    print("-" * 60)
    index = FAISSIndex(dimension=embeddings.shape[1], mode='text')
    index.build(embeddings)
    
    # Save index and embeddings
    print("\n💾 Saving files...")
    index.save(str(INDEX_DIR / "cve_faiss.index"))
    
    # Save embeddings
    import numpy as np
    np.save(str(INDEX_DIR / "cve_embeddings.npy"), embeddings)
    print(f"✅ Saved embeddings to {INDEX_DIR / 'cve_embeddings.npy'}")
    
    print("\n" + "="*60)
    print("✅ FAISS Index Built Successfully!")
    print("="*60)
    print(f"\nFiles created:")
    print(f"  - {INDEX_DIR / 'cve_faiss.index'}")
    print(f"  - {INDEX_DIR / 'cve_embeddings.npy'}")
    print(f"\nYou can now run:")
    print(f"  - API: python -m uvicorn src.api.main:app --reload")
    print(f"  - UI:  streamlit run ui/streamlit_app.py")
    print()
    
    return index


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Build FAISS index from CVE database')
    parser.add_argument(
        '--csv',
        type=str,
        default=None,
        help='Path to CVE CSV file (default: data/cve_database.csv)'
    )
    parser.add_argument(
        '--batch-size',
        type=int,
        default=64,
        help='Batch size for embedding generation (default: 64)'
    )
    parser.add_argument(
        '--no-progress',
        action='store_true',
        help='Disable progress bars'
    )
    
    args = parser.parse_args()
    
    try:
        build_index(
            csv_path=args.csv,
            batch_size=args.batch_size,
            show_progress=not args.no_progress
        )
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        print(f"\nMake sure you have:")
        print(f"  1. Downloaded the CVE database CSV file")
        print(f"  2. Placed it at: {CVE_CSV_PATH}")
        print(f"  3. The CSV has columns: CVE_ID, CWE, CVSS_Score, Severity, Year, Clean_Description")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
