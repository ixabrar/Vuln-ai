"""
FastAPI Backend - REST API for Vulnerability Scanner
====================================================

Endpoints:
- POST /scan - Scan code for vulnerabilities
- GET /health - Check if scanner is ready
- GET /stats - Get CVE database statistics

Usage:
    uvicorn src.api.main:app --reload --port 8000
    
Then visit: http://localhost:8000/docs for API documentation

Author: Built step by step!
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.scanner.vulnerability_scanner import VulnerabilityScanner


# ============================================
# 📦 API Models (Request/Response Schemas)
# ============================================

class ScanRequest(BaseModel):
    """Request body for scanning code."""
    code: str = Field(..., description="Source code to scan", min_length=1)
    threshold: float = Field(0.5, description="Minimum similarity score (0-1)", ge=0, le=1)
    top_k: int = Field(10, description="Max results per chunk", ge=1, le=50)
    
    class Config:
        json_schema_extra = {
            "example": {
                "code": "def login(user, pwd):\n    query = f\"SELECT * FROM users WHERE u='{user}'\"",
                "threshold": 0.5,
                "top_k": 10
            }
        }


class VulnerabilityResponse(BaseModel):
    """Single vulnerability match."""
    code_snippet: str
    chunk_type: str
    chunk_name: Optional[str]
    start_line: int
    end_line: int
    cve_id: str
    cwe: str
    similarity_score: float
    severity: str
    cvss_score: float
    description: str


class ScanResponse(BaseModel):
    """Complete scan result."""
    vulnerability_count: int
    highest_severity: Optional[str]
    total_chunks_scanned: int
    code_length: int
    matches: List[VulnerabilityResponse]


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    scanner_ready: bool
    cve_count: int


class StatsResponse(BaseModel):
    """CVE database statistics."""
    total_cves: int
    years_covered: str
    severity_distribution: dict


# ============================================
# 🚀 FastAPI Application
# ============================================

app = FastAPI(
    title="🔒 CVE Vulnerability Scanner API",
    description="""
    AI-powered vulnerability scanner that analyzes code against 168K+ CVEs.
    
    ## How it works:
    1. **Submit code** via POST /scan
    2. **Code is chunked** into functions/classes
    3. **CodeBERT** converts code to embeddings
    4. **FAISS** searches for similar CVE descriptions
    5. **Results** show matching vulnerabilities with similarity scores
    
    ## Features:
    - 🧠 AI-based semantic matching (not just regex!)
    - 📊 168,516 real CVEs from NVD database
    - ⚡ Fast FAISS vector search
    - 🎯 Configurable similarity threshold
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Allow CORS for Streamlit UI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global scanner instance
scanner: Optional[VulnerabilityScanner] = None


# ============================================
# 🔧 Startup Event - Load Scanner
# ============================================

@app.on_event("startup")
async def startup_event():
    """Load scanner when API starts."""
    global scanner
    print("\n🚀 Starting CVE Vulnerability Scanner API...")
    
    scanner = VulnerabilityScanner()
    scanner.initialize(build_index=False)  # Load existing index
    
    print("✅ API Ready! Visit http://localhost:8000/docs")


# ============================================
# 📍 API Endpoints
# ============================================

@app.get("/", tags=["Info"])
async def root():
    """Welcome message."""
    return {
        "message": "🔒 CVE Vulnerability Scanner API",
        "docs": "/docs",
        "health": "/health",
        "scan": "POST /scan"
    }


@app.get("/health", response_model=HealthResponse, tags=["Info"])
async def health_check():
    """Check if scanner is ready."""
    global scanner
    
    if scanner is None or not scanner._initialized:
        return HealthResponse(
            status="initializing",
            scanner_ready=False,
            cve_count=0
        )
    
    return HealthResponse(
        status="ready",
        scanner_ready=True,
        cve_count=len(scanner.cve_loader.df)
    )


@app.get("/stats", response_model=StatsResponse, tags=["Info"])
async def get_stats():
    """Get CVE database statistics."""
    global scanner
    
    if scanner is None or not scanner._initialized:
        raise HTTPException(status_code=503, detail="Scanner not ready")
    
    df = scanner.cve_loader.df
    col = scanner.cve_loader.column_map
    
    return StatsResponse(
        total_cves=len(df),
        years_covered=f"{df[col['year']].min()} - {df[col['year']].max()}",
        severity_distribution=df[col['severity']].value_counts().to_dict()
    )


@app.post("/scan", response_model=ScanResponse, tags=["Scanning"])
async def scan_code(request: ScanRequest):
    """
    🔍 Scan code for vulnerabilities.
    
    Submit source code and get back potential CVE matches
    with similarity scores.
    """
    global scanner
    
    if scanner is None or not scanner._initialized:
        raise HTTPException(status_code=503, detail="Scanner not ready. Please wait...")
    
    try:
        # Run the scan
        result = scanner.scan(
            code=request.code,
            threshold=request.threshold,
            top_k=request.top_k
        )
        
        # Convert to response model
        return ScanResponse(**result.to_dict())
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Scan failed: {str(e)}")


# ============================================
# 🧪 Run directly for testing
# ============================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
