"""
FAISS Index - Fast Vector Similarity Search
============================================

This creates a FAISS index from CVE embeddings for 
lightning-fast similarity search.

Flow:
1. Load CVE descriptions
2. Convert to embeddings (using SentenceBERT)
3. Store in FAISS index
4. Search finds similar CVEs instantly!

Author: Built step by step!
"""

import numpy as np
import faiss
from typing import List, Tuple, Optional
from pathlib import Path
import pickle
import sys
sys.path.append(str(__file__).rsplit('src', 1)[0])

from config.settings import FAISS_INDEX_PATH, TOP_K_RESULTS


class FAISSIndex:
    """
    FAISS vector index for CVE similarity search.
    
    Supports two modes:
    1. TEXT MODE (default): Search using SentenceBERT embeddings of descriptions
    2. CODE MODE: Search using CodeBERT embeddings directly
    
    For reducing false positives, use CODE MODE - semantic matching between
    code embeddings and description embeddings in a unified space.
    
    Usage:
        # Build from descriptions
        index = FAISSIndex(dimension=384, mode='text')
        index.build(desc_embeddings)
        
        # Or build unified index
        index = FAISSIndex(dimension=768, mode='unified')
        index.build_unified(code_descriptions_embeddings)
    """
    
    def __init__(self, dimension: int = 384, mode: str = 'text'):
        """
        Initialize FAISS index.
        
        Args:
            dimension: Embedding dimension (384 for SentenceBERT, 768 for CodeBERT)
            mode: 'text' (SentenceBERT) or 'code' (CodeBERT) or 'unified'
        """
        self.dimension = dimension
        self.index = None
        self.num_vectors = 0
        self.mode = mode
    
    def build(self, embeddings: np.ndarray) -> None:
        """
        Build FAISS index from embeddings.
        
        Args:
            embeddings: NumPy array of shape (num_vectors, dimension)
        """
        print(f"🔨 Building FAISS index...")
        print(f"   Embedding shape: {embeddings.shape}")
        
        # Ensure float32 (FAISS requirement)
        embeddings = embeddings.astype(np.float32)
        
        # Create L2 distance index
        # IndexFlatIP = Inner Product (cosine similarity when normalized)
        # IndexFlatL2 = Euclidean distance
        self.index = faiss.IndexFlatIP(self.dimension)
        
        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(embeddings)
        
        # Add vectors to index
        self.index.add(embeddings)
        self.num_vectors = len(embeddings)
        
        print(f"✅ Built index with {self.num_vectors:,} vectors")
    
    def search(
        self, 
        query_embedding: np.ndarray, 
        k: int = TOP_K_RESULTS
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Search for similar vectors.
        
        Args:
            query_embedding: Query vector (1D or 2D)
            k: Number of results to return
            
        Returns:
            Tuple of (distances, indices)
            - distances: Similarity scores (higher = more similar)
            - indices: Indices in original array
        """
        if self.index is None:
            raise ValueError("Index not built! Call build() first.")
        
        # Ensure correct shape and type
        query = query_embedding.astype(np.float32)
        if query.ndim == 1:
            query = query.reshape(1, -1)
        
        # Normalize for cosine similarity
        faiss.normalize_L2(query)
        
        # Search!
        distances, indices = self.index.search(query, k)
        
        return distances[0], indices[0]
    
    def save(self, path: Path = FAISS_INDEX_PATH) -> None:
        """
        Save FAISS index to disk.
        
        Args:
            path: Where to save the index
        """
        if self.index is None:
            raise ValueError("No index to save!")
        
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        # Save FAISS index
        faiss.write_index(self.index, str(path))
        
        # Save metadata
        meta_path = path.with_suffix('.meta')
        with open(meta_path, 'wb') as f:
            pickle.dump({
                'dimension': self.dimension,
                'num_vectors': self.num_vectors
            }, f)
        
        print(f"💾 Saved index to: {path}")
    
    def load(self, path: Path = FAISS_INDEX_PATH) -> None:
        """
        Load FAISS index from disk.
        
        Args:
            path: Where to load from
        """
        path = Path(path)
        
        if not path.exists():
            raise FileNotFoundError(f"Index not found: {path}")
        
        # Load FAISS index
        self.index = faiss.read_index(str(path))
        
        # Load metadata
        meta_path = path.with_suffix('.meta')
        if meta_path.exists():
            with open(meta_path, 'rb') as f:
                meta = pickle.load(f)
                self.dimension = meta['dimension']
                self.num_vectors = meta['num_vectors']
        else:
            self.num_vectors = self.index.ntotal
        
        print(f"📂 Loaded index: {self.num_vectors:,} vectors, dim={self.dimension}")


# ============================================
# 🧪 TEST FAISS INDEX
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("Testing FAISS Index")
    print("=" * 50)
    
    # Create dummy embeddings for testing
    print("\n📊 Creating test embeddings...")
    np.random.seed(42)
    
    # Simulate 1000 CVE embeddings (384-dim like SentenceBERT)
    num_vectors = 1000
    dimension = 384
    embeddings = np.random.randn(num_vectors, dimension).astype(np.float32)
    
    print(f"   Test embeddings shape: {embeddings.shape}")
    
    # Build index
    index = FAISSIndex(dimension=dimension)
    index.build(embeddings)
    
    # Search test
    print("\n🔍 Testing search...")
    query = embeddings[42]  # Use existing vector as query
    distances, indices = index.search(query, k=5)
    
    print(f"   Query: vector #42")
    print(f"   Top 5 results:")
    for i, (dist, idx) in enumerate(zip(distances, indices)):
        print(f"     {i+1}. Index {idx}, similarity: {dist:.4f}")
    
    # First result should be itself with similarity ~1.0
    print(f"\n   ✅ First result is index {indices[0]} with similarity {distances[0]:.4f}")
    print("   (Should be 42 with similarity ~1.0)")
    
    # Test save/load
    print("\n💾 Testing save/load...")
    test_path = Path("data/test_index.faiss")
    index.save(test_path)
    
    new_index = FAISSIndex(dimension=dimension)
    new_index.load(test_path)
    
    # Verify loaded index works
    distances2, indices2 = new_index.search(query, k=5)
    print(f"   After reload - same results: {np.array_equal(indices, indices2)}")
    
    # Cleanup test files
    import os
    os.remove(test_path)
    os.remove(test_path.with_suffix('.meta'))
    print("   Cleaned up test files.")
