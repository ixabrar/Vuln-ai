"""
SentenceBERT Embedder - CVE Description Embeddings
==================================================

Uses sentence-transformers to create embeddings from
CVE descriptions. These are searched via FAISS!

Model: all-MiniLM-L6-v2
- 384-dimensional embeddings
- Fast and accurate
- Good for semantic similarity

Author: Built step by step!
"""

import numpy as np
from typing import List, Union
from sentence_transformers import SentenceTransformer
import sys
sys.path.append(str(__file__).rsplit('src', 1)[0])

from config.settings import SENTENCEBERT_MODEL, SENTENCEBERT_EMBEDDING_DIM


class SentenceBertEmbedder:
    """
    Embed text using SentenceBERT.
    
    This embeds CVE descriptions so we can search them!
    
    Usage:
        embedder = SentenceBertEmbedder()
        embedding = embedder.embed("SQL injection vulnerability...")
        embeddings = embedder.embed_batch(["desc1", "desc2", ...])
    """
    
    def __init__(self, model_name: str = SENTENCEBERT_MODEL):
        """
        Initialize SentenceBERT embedder.
        
        Args:
            model_name: HuggingFace model name
        """
        print(f"📦 Loading SentenceBERT: {model_name}")
        self.model = SentenceTransformer(model_name)
        self.dimension = SENTENCEBERT_EMBEDDING_DIM
        print(f"✅ Loaded! Dimension: {self.dimension}")
    
    def embed(self, text: str) -> np.ndarray:
        """
        Embed single text.
        
        Args:
            text: Text to embed
            
        Returns:
            NumPy array of shape (384,)
        """
        return self.model.encode(text, convert_to_numpy=True)
    
    def embed_batch(
        self, 
        texts: List[str], 
        batch_size: int = 64,
        show_progress: bool = True
    ) -> np.ndarray:
        """
        Embed multiple texts efficiently.
        
        Args:
            texts: List of texts
            batch_size: Processing batch size
            show_progress: Show progress bar
            
        Returns:
            NumPy array of shape (num_texts, 384)
        """
        return self.model.encode(
            texts, 
            batch_size=batch_size,
            show_progress_bar=show_progress,
            convert_to_numpy=True
        )
    
    def compute_similarity(
        self, 
        embedding1: np.ndarray, 
        embedding2: np.ndarray
    ) -> float:
        """
        Compute cosine similarity between two embeddings.
        
        Args:
            embedding1: First embedding
            embedding2: Second embedding
            
        Returns:
            Similarity score (0-1)
        """
        # Normalize
        norm1 = np.linalg.norm(embedding1)
        norm2 = np.linalg.norm(embedding2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return float(np.dot(embedding1, embedding2) / (norm1 * norm2))


# ============================================
# 🧪 TEST SENTENCEBERT
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("Testing SentenceBERT Embedder")
    print("=" * 50)
    
    embedder = SentenceBertEmbedder()
    
    # Test CVE-like descriptions
    descriptions = [
        "SQL injection vulnerability allows attackers to execute arbitrary SQL commands",
        "Cross-site scripting (XSS) vulnerability in the web interface",
        "Buffer overflow in memory handling leads to remote code execution",
        "SQL injection in login form allows authentication bypass",  # Similar to first
    ]
    
    print(f"\n📝 Embedding {len(descriptions)} CVE descriptions...")
    embeddings = embedder.embed_batch(descriptions, show_progress=False)
    print(f"   Shape: {embeddings.shape}")
    
    # Test similarity
    print("\n🔍 Similarity Matrix:")
    print("-" * 50)
    
    for i in range(len(descriptions)):
        for j in range(i+1, len(descriptions)):
            sim = embedder.compute_similarity(embeddings[i], embeddings[j])
            print(f"   [{i}] vs [{j}]: {sim:.4f}")
            print(f"       '{descriptions[i][:40]}...'")
            print(f"       vs '{descriptions[j][:40]}...'")
            print()
    
    # The two SQL injection ones should be most similar
    sim_sql = embedder.compute_similarity(embeddings[0], embeddings[3])
    print(f"✅ SQL injection similarity: {sim_sql:.4f}")
    print("   (Two SQL injection descriptions should be highly similar!)")
