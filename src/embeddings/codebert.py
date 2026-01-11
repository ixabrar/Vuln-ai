"""
CodeBERT Embedder - Convert source code to vectors
===================================================

CodeBERT is trained on:
- 6 million code samples from GitHub
- Multiple languages (Python, Java, JavaScript, etc.)
- Code + natural language pairs

WHY USE IT?
- Understands code syntax and patterns
- Can match code to vulnerability descriptions
- Better than generic text models for code

Author: Built step by step!
"""

import torch
import numpy as np
from typing import List, Union
from transformers import AutoTokenizer, AutoModel
import sys
sys.path.append(str(__file__).rsplit('src', 1)[0])

from config.settings import CODEBERT_MODEL, CODEBERT_EMBEDDING_DIM


class CodeBertEmbedder:
    """
    Converts source code into vector embeddings using CodeBERT.
    
    Usage:
        embedder = CodeBertEmbedder()
        vector = embedder.embed("def hello(): print('hi')")
        print(vector.shape)  # (768,)
    """
    
    def __init__(self, model_name: str = CODEBERT_MODEL):
        """
        Initialize CodeBERT model.
        
        Args:
            model_name: HuggingFace model name
        """
        print(f"🤖 Loading CodeBERT model: {model_name}")
        
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"   Using device: {self.device}")
        
        # Load tokenizer and model
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModel.from_pretrained(model_name)
        self.model.to(self.device)
        self.model.eval()  # Set to evaluation mode
        
        self.embedding_dim = CODEBERT_EMBEDDING_DIM
        print(f"✅ CodeBERT loaded! Embedding dimension: {self.embedding_dim}")
    
    def embed(self, code: str) -> np.ndarray:
        """
        Convert a single code snippet to a vector.
        
        Args:
            code: Source code string
            
        Returns:
            numpy array of shape (768,)
        """
        return self.embed_batch([code])[0]
    
    def embed_batch(self, codes: List[str], batch_size: int = 8) -> np.ndarray:
        """
        Convert multiple code snippets to vectors.
        
        Args:
            codes: List of code strings
            batch_size: How many to process at once
            
        Returns:
            numpy array of shape (n_codes, 768)
        """
        all_embeddings = []
        
        with torch.no_grad():  # No gradients needed for inference
            for i in range(0, len(codes), batch_size):
                batch = codes[i:i + batch_size]
                
                # Tokenize the batch
                inputs = self.tokenizer(
                    batch,
                    padding=True,
                    truncation=True,
                    max_length=512,
                    return_tensors='pt'
                )
                
                # Move to device (GPU if available)
                inputs = {k: v.to(self.device) for k, v in inputs.items()}
                
                # Get embeddings from model
                outputs = self.model(**inputs)
                
                # Use [CLS] token embedding (first token)
                # This represents the entire code snippet
                embeddings = outputs.last_hidden_state[:, 0, :].cpu().numpy()
                all_embeddings.append(embeddings)
        
        return np.vstack(all_embeddings)
    
    def compute_similarity(self, code1: str, code2: str) -> float:
        """
        Compute similarity between two code snippets.
        
        Args:
            code1: First code snippet
            code2: Second code snippet
            
        Returns:
            Similarity score (0 to 1)
        """
        emb1 = self.embed(code1)
        emb2 = self.embed(code2)
        
        # Cosine similarity
        similarity = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
        return float(similarity)


# ============================================
# 🧪 TEST CODEBERT
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("Testing CodeBERT Embedder")
    print("=" * 50)
    
    # Initialize (this will download model on first run)
    embedder = CodeBertEmbedder()
    
    # Test code samples
    code1 = '''
def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id
    return db.execute(query)
'''
    
    code2 = '''
def fetch_data(id):
    sql = "SELECT * FROM data WHERE id = " + id
    return database.query(sql)
'''
    
    code3 = '''
def hello_world():
    print("Hello, World!")
    return 42
'''
    
    print("\n📊 Testing embeddings...")
    
    # Get embeddings
    emb1 = embedder.embed(code1)
    print(f"Code 1 embedding shape: {emb1.shape}")
    
    # Test similarity
    print("\n🔍 Similarity tests:")
    print(f"SQL injection code 1 vs code 2: {embedder.compute_similarity(code1, code2):.4f}")
    print(f"SQL injection code 1 vs hello_world: {embedder.compute_similarity(code1, code3):.4f}")
    
    print("\n✅ CodeBERT is working!")
