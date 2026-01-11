"""
CVE Loader - Load CVE database from CSV
=======================================

Loads your 168,516 CVEs from the CSV file.

CSV Columns:
- CVE_ID: Unique identifier (e.g., CVE-2021-44228)
- CWE: Weakness type (e.g., CWE-89)
- CVSS_Score: Severity 0-10
- Severity: LOW/MEDIUM/HIGH/CRITICAL
- Year: Publication year
- Clean_Description: What the vulnerability does

Author: Built step by step!
"""

import pandas as pd
from typing import List, Dict, Optional
from pathlib import Path
import sys
sys.path.append(str(__file__).rsplit('src', 1)[0])

from config.settings import CVE_CSV_PATH, CSV_COLUMNS


class CVELoader:
    """
    Load and query CVE database from CSV.
    
    Usage:
        loader = CVELoader()
        df = loader.load()
        print(f"Loaded {len(df)} CVEs!")
    """
    
    def __init__(self, csv_path: Path = CVE_CSV_PATH):
        """
        Initialize CVE Loader.
        
        Args:
            csv_path: Path to CVE CSV file
        """
        self.csv_path = csv_path
        self.df = None
        self.column_map = CSV_COLUMNS
    
    def load(self) -> pd.DataFrame:
        """
        Load CVE database from CSV.
        
        Returns:
            pandas DataFrame with all CVEs
        """
        if self.df is not None:
            return self.df
        
        print(f"📂 Loading CVE database from: {self.csv_path}")
        
        self.df = pd.read_csv(self.csv_path)
        
        # Clean up any NaN descriptions
        self.df[self.column_map['description']] = self.df[self.column_map['description']].fillna('')
        
        print(f"✅ Loaded {len(self.df):,} CVEs!")
        print(f"   Years: {self.df[self.column_map['year']].min()} - {self.df[self.column_map['year']].max()}")
        print(f"   Severity distribution:")
        print(self.df[self.column_map['severity']].value_counts().to_string())
        
        return self.df
    
    def get_descriptions(self) -> List[str]:
        """
        Get all CVE descriptions for embedding.
        
        Returns:
            List of description strings
        """
        if self.df is None:
            self.load()
        
        return self.df[self.column_map['description']].tolist()
    
    def get_cve_by_index(self, index: int) -> Dict:
        """
        Get CVE details by DataFrame index.
        
        Args:
            index: Row index
            
        Returns:
            Dictionary with CVE details
        """
        if self.df is None:
            self.load()
        
        row = self.df.iloc[index]
        return {
            'cve_id': row[self.column_map['cve_id']],
            'cwe': row[self.column_map['cwe']],
            'cvss_score': row[self.column_map['cvss']],
            'severity': row[self.column_map['severity']],
            'year': row[self.column_map['year']],
            'description': row[self.column_map['description']]
        }
    
    def get_cve_by_id(self, cve_id: str) -> Optional[Dict]:
        """
        Get CVE by its ID (e.g., CVE-2021-44228).
        
        Args:
            cve_id: CVE identifier
            
        Returns:
            Dictionary with CVE details or None
        """
        if self.df is None:
            self.load()
        
        mask = self.df[self.column_map['cve_id']] == cve_id
        if mask.any():
            row = self.df[mask].iloc[0]
            return {
                'cve_id': row[self.column_map['cve_id']],
                'cwe': row[self.column_map['cwe']],
                'cvss_score': row[self.column_map['cvss']],
                'severity': row[self.column_map['severity']],
                'year': row[self.column_map['year']],
                'description': row[self.column_map['description']]
            }
        return None
    
    def search_by_cwe(self, cwe: str) -> pd.DataFrame:
        """
        Find all CVEs with a specific CWE.
        
        Args:
            cwe: CWE identifier (e.g., CWE-89)
            
        Returns:
            DataFrame of matching CVEs
        """
        if self.df is None:
            self.load()
        
        return self.df[self.df[self.column_map['cwe']] == cwe]


# ============================================
# 🧪 TEST CVE LOADER
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("Testing CVE Loader")
    print("=" * 50)
    
    loader = CVELoader()
    df = loader.load()
    
    print("\n📊 Sample CVEs:")
    print("-" * 50)
    
    # Show first 3 CVEs
    for i in range(3):
        cve = loader.get_cve_by_index(i)
        print(f"\n{cve['cve_id']} ({cve['severity']}, CVSS: {cve['cvss_score']})")
        print(f"   CWE: {cve['cwe']}")
        print(f"   Description: {cve['description'][:100]}...")
    
    # Search for SQL injection CVEs
    print("\n\n🔍 SQL Injection CVEs (CWE-89):")
    sql_cves = loader.search_by_cwe('CWE-89')
    print(f"   Found {len(sql_cves):,} CVEs with CWE-89 (SQL Injection)")
