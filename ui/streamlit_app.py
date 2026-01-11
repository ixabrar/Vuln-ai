"""
Streamlit UI - Web Interface for Vulnerability Scanner
======================================================

A beautiful web interface where you can:
- Paste your code
- See vulnerability results
- Filter by severity
- View CVE details

Usage:
    streamlit run ui/streamlit_app.py
    
Then visit: http://localhost:8501

Author: Built step by step!
"""

import streamlit as st
import sys
from pathlib import Path
import time

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from src.scanner.vulnerability_scanner import VulnerabilityScanner


# ============================================
# 📦 Page Configuration
# ============================================

st.set_page_config(
    page_title="🔒 CVE Vulnerability Scanner",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================
# 🎨 Custom CSS
# ============================================

st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
    }
    .vulnerability-card {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        border-left: 5px solid;
    }
    .severity-critical { border-color: #dc3545; }
    .severity-high { border-color: #fd7e14; }
    .severity-medium { border-color: #ffc107; }
    .severity-low { border-color: #28a745; }
    .score-badge {
        display: inline-block;
        padding: 0.25rem 0.5rem;
        border-radius: 5px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


# ============================================
# 🔧 Initialize Scanner (cached)
# ============================================

@st.cache_resource(show_spinner=False)
def load_scanner():
    """Load scanner once and cache it."""
    scanner = VulnerabilityScanner()
    scanner.initialize(build_index=False)
    return scanner


# ============================================
# 🎯 Main App
# ============================================

def main():
    # Header
    st.markdown('<h1 class="main-header">🔒 CVE Vulnerability Scanner</h1>', unsafe_allow_html=True)
    st.markdown("""
    <p style="text-align: center; color: #666;">
        AI-powered code analysis against 168,516 real CVEs
    </p>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        threshold = st.slider(
            "Similarity Threshold",
            min_value=0.0,
            max_value=1.0,
            value=0.5,
            step=0.05,
            help="Minimum similarity score to show (higher = fewer, more accurate results)"
        )
        
        top_k = st.slider(
            "Max Results per Chunk",
            min_value=1,
            max_value=20,
            value=5,
            help="Maximum number of CVE matches per code chunk"
        )
        
        severity_filter = st.multiselect(
            "Filter by Severity",
            options=["CRITICAL", "HIGH", "MEDIUM", "LOW"],
            default=["CRITICAL", "HIGH", "MEDIUM", "LOW"],
            help="Show only selected severity levels"
        )
        
        st.divider()
        
        st.header("📊 Database Info")
        st.metric("Total CVEs", "168,516")
        st.metric("Years Covered", "2019 - 2026")
    
    # Main content - two columns
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Enter Your Code")
        
        # Sample code button
        if st.button("📋 Load Sample Vulnerable Code"):
            st.session_state.code_input = '''import sqlite3
import os

def login(username, password):
    """Check user credentials - VULNERABLE to SQL injection!"""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # BAD: String formatting with user input
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    
    return cursor.fetchone()


def execute_command(user_input):
    """Run a command - VULNERABLE to command injection!"""
    # BAD: Directly executing user input
    os.system(f"echo {user_input}")


def read_user_file(filename):
    """Read a file - VULNERABLE to path traversal!"""
    # BAD: No validation of filename
    with open(f"/uploads/{filename}", 'r') as f:
        return f.read()
'''
        
        code = st.text_area(
            "Paste your code here:",
            value=st.session_state.get('code_input', ''),
            height=400,
            placeholder="Paste Python, JavaScript, or any code here...",
            key="code_area"
        )
        
        scan_button = st.button("🔍 Scan for Vulnerabilities", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("🚨 Scan Results")
        
        if scan_button and code.strip():
            # Load scanner
            with st.spinner("🔄 Loading AI models..."):
                scanner = load_scanner()
            
            # Run scan
            with st.spinner("🔍 Analyzing code..."):
                start_time = time.time()
                result = scanner.scan(code, threshold=threshold, top_k=top_k)
                scan_time = time.time() - start_time
            
            # Filter by severity
            filtered_matches = [
                m for m in result.matches 
                if m.severity in severity_filter
            ]
            
            # Summary metrics
            metrics_cols = st.columns(4)
            metrics_cols[0].metric("Vulnerabilities", len(filtered_matches))
            metrics_cols[1].metric("Highest Severity", result.highest_severity or "None")
            metrics_cols[2].metric("Chunks Scanned", result.total_chunks_scanned)
            metrics_cols[3].metric("Scan Time", f"{scan_time:.1f}s")
            
            st.divider()
            
            if not filtered_matches:
                st.success("✅ No vulnerabilities found above threshold!")
            else:
                # Group by chunk
                chunks_seen = set()
                
                for match in filtered_matches:
                    chunk_key = f"{match.chunk.name}_{match.chunk.start_line}"
                    
                    # Show chunk header once
                    if chunk_key not in chunks_seen:
                        chunks_seen.add(chunk_key)
                        st.markdown(f"### 📦 `{match.chunk.name}` (lines {match.chunk.start_line}-{match.chunk.end_line})")
                    
                    # Severity color
                    severity_colors = {
                        "CRITICAL": "🔴",
                        "HIGH": "🟠",
                        "MEDIUM": "🟡",
                        "LOW": "🟢"
                    }
                    
                    # Vulnerability card
                    with st.expander(
                        f"{severity_colors.get(match.severity, '⚪')} **{match.cve_id}** - {match.similarity_score:.1%} match",
                        expanded=(match.severity == "CRITICAL")
                    ):
                        info_cols = st.columns(4)
                        info_cols[0].markdown(f"**Severity:** {match.severity}")
                        info_cols[1].markdown(f"**CVSS:** {match.cvss_score}")
                        info_cols[2].markdown(f"**CWE:** {match.cwe}")
                        info_cols[3].markdown(f"**Score:** {match.similarity_score:.2%}")
                        
                        st.markdown("**Description:**")
                        st.info(match.description)
                        
                        st.markdown("**Matched Code:**")
                        st.code(match.chunk.content[:500], language="python")
        
        elif scan_button:
            st.warning("⚠️ Please enter some code to scan!")
        else:
            st.info("👆 Enter code on the left and click 'Scan for Vulnerabilities'")
    
    # Footer
    st.divider()
    st.markdown("""
    <p style="text-align: center; color: #888; font-size: 0.8rem;">
        🔒 CVE Vulnerability Scanner | Built with CodeBERT + SentenceBERT + FAISS<br>
        Database: 168,516 CVEs from NVD (2019-2026)
    </p>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
