"""
Code Chunker - Split source code into analyzable pieces
========================================================

This module breaks down source code into meaningful chunks:
- Functions
- Classes  
- Code blocks

WHY CHUNK?
- CodeBERT has a limit of ~512 tokens
- Smaller chunks = more accurate matching
- Each chunk gets its own vulnerability analysis

Author: Built step by step!
"""

import re
from dataclasses import dataclass
from typing import List, Optional
import sys
sys.path.append(str(__file__).rsplit('src', 1)[0])

from config.settings import MAX_CHUNK_SIZE, CHUNK_OVERLAP


@dataclass
class CodeChunk:
    """
    Represents a piece of code to analyze.
    
    Attributes:
        content: The actual code text
        start_line: Starting line number in original code
        end_line: Ending line number in original code
        chunk_type: 'function', 'class', or 'block'
        name: Name of function/class (if applicable)
    """
    content: str
    start_line: int
    end_line: int
    chunk_type: str  # 'function', 'class', 'block'
    name: Optional[str] = None
    
    def __repr__(self):
        return f"CodeChunk({self.chunk_type}: {self.name or 'unnamed'}, lines {self.start_line}-{self.end_line})"


class CodeChunker:
    """
    Splits source code into analyzable chunks.
    
    Usage:
        chunker = CodeChunker()
        chunks = chunker.chunk_code(source_code)
        for chunk in chunks:
            print(chunk.content)
    """
    
    def __init__(self, max_size: int = MAX_CHUNK_SIZE, overlap: int = CHUNK_OVERLAP):
        """
        Initialize the chunker.
        
        Args:
            max_size: Maximum characters per chunk
            overlap: Characters to overlap between chunks
        """
        self.max_size = max_size
        self.overlap = overlap
        
        # Patterns to detect code structures
        # Works for Python, JavaScript, Java, C/C++
        self.patterns = {
            'python_function': r'^(\s*)(async\s+)?def\s+(\w+)\s*\(',
            'python_class': r'^(\s*)class\s+(\w+)',
            'js_function': r'^(\s*)(async\s+)?function\s+(\w+)\s*\(',
            'js_arrow': r'^(\s*)(?:const|let|var)\s+(\w+)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>',
            'java_method': r'^(\s*)(?:public|private|protected)?\s*(?:static)?\s*\w+\s+(\w+)\s*\(',
            'c_function': r'^(\s*)(?:\w+\s+)+(\w+)\s*\([^)]*\)\s*\{',
        }
    
    def chunk_code(self, code: str, language: Optional[str] = None) -> List[CodeChunk]:
        """
        Split code into chunks.
        
        Args:
            code: Source code to chunk
            language: Optional language hint ('python', 'javascript', etc.)
            
        Returns:
            List of CodeChunk objects
        """
        if not code or not code.strip():
            return []
        
        lines = code.split('\n')
        chunks = []
        
        # Try to detect functions and classes
        structure_chunks = self._find_structures(code, lines)
        
        if structure_chunks:
            chunks.extend(structure_chunks)
        else:
            # No structures found, use simple size-based chunking
            chunks.extend(self._simple_chunk(code, lines))
        
        return chunks
    
    def _find_structures(self, code: str, lines: List[str]) -> List[CodeChunk]:
        """
        Find functions, classes, and methods in code.
        
        Returns list of CodeChunks for each structure found.
        """
        chunks = []
        used_lines = set()  # Track which lines are already in a chunk
        
        for i, line in enumerate(lines):
            if i in used_lines:
                continue
                
            # Check each pattern
            for pattern_name, pattern in self.patterns.items():
                match = re.match(pattern, line, re.MULTILINE)
                if match:
                    # Found a structure! Extract it
                    indent = len(match.group(1)) if match.group(1) else 0
                    name = match.groups()[-1]  # Last group is usually the name
                    
                    # Find the end of this structure
                    end_line = self._find_structure_end(lines, i, indent)
                    
                    # Extract the chunk
                    chunk_lines = lines[i:end_line + 1]
                    chunk_content = '\n'.join(chunk_lines)
                    
                    # Only add if within size limit
                    if len(chunk_content) <= self.max_size:
                        chunk_type = 'class' if 'class' in pattern_name else 'function'
                        chunks.append(CodeChunk(
                            content=chunk_content,
                            start_line=i + 1,  # 1-indexed
                            end_line=end_line + 1,
                            chunk_type=chunk_type,
                            name=name
                        ))
                        
                        # Mark lines as used
                        for j in range(i, end_line + 1):
                            used_lines.add(j)
                    else:
                        # Structure too large, sub-chunk it
                        sub_chunks = self._simple_chunk(chunk_content, chunk_lines, start_line=i + 1)
                        chunks.extend(sub_chunks)
                        for j in range(i, end_line + 1):
                            used_lines.add(j)
                    
                    break  # Move to next line
        
        # Handle any remaining code not in structures
        remaining_lines = []
        remaining_start = None
        
        for i, line in enumerate(lines):
            if i not in used_lines and line.strip():
                if remaining_start is None:
                    remaining_start = i
                remaining_lines.append(line)
            elif remaining_lines:
                # End of a remaining block
                chunk_content = '\n'.join(remaining_lines)
                if chunk_content.strip():
                    chunks.append(CodeChunk(
                        content=chunk_content,
                        start_line=remaining_start + 1,
                        end_line=i,
                        chunk_type='block',
                        name=None
                    ))
                remaining_lines = []
                remaining_start = None
        
        # Don't forget last remaining block
        if remaining_lines:
            chunk_content = '\n'.join(remaining_lines)
            if chunk_content.strip():
                chunks.append(CodeChunk(
                    content=chunk_content,
                    start_line=remaining_start + 1,
                    end_line=len(lines),
                    chunk_type='block',
                    name=None
                ))
        
        return chunks
    
    def _find_structure_end(self, lines: List[str], start: int, base_indent: int) -> int:
        """
        Find where a function/class ends based on indentation.
        
        For Python-style: Look for dedent
        For C-style: Count braces
        """
        # Check if it's brace-based (C, Java, JS)
        has_brace = '{' in lines[start]
        
        if has_brace:
            # Count braces
            brace_count = 0
            for i in range(start, len(lines)):
                brace_count += lines[i].count('{')
                brace_count -= lines[i].count('}')
                if brace_count == 0 and i > start:
                    return i
            return len(lines) - 1
        else:
            # Indentation-based (Python)
            for i in range(start + 1, len(lines)):
                line = lines[i]
                if not line.strip():  # Empty line
                    continue
                
                current_indent = len(line) - len(line.lstrip())
                if current_indent <= base_indent and line.strip():
                    return i - 1
            
            return len(lines) - 1
    
    def _simple_chunk(self, code: str, lines: List[str], start_line: int = 1) -> List[CodeChunk]:
        """
        Simple size-based chunking when no structures found.
        
        Splits code into chunks of max_size with overlap.
        """
        chunks = []
        current_chunk = []
        current_size = 0
        chunk_start = start_line
        
        for i, line in enumerate(lines):
            line_size = len(line) + 1  # +1 for newline
            
            if current_size + line_size > self.max_size and current_chunk:
                # Save current chunk
                chunks.append(CodeChunk(
                    content='\n'.join(current_chunk),
                    start_line=chunk_start,
                    end_line=chunk_start + len(current_chunk) - 1,
                    chunk_type='block',
                    name=None
                ))
                
                # Start new chunk with overlap
                overlap_lines = current_chunk[-3:] if len(current_chunk) > 3 else current_chunk
                current_chunk = overlap_lines.copy()
                current_size = sum(len(l) + 1 for l in current_chunk)
                chunk_start = start_line + i - len(overlap_lines)
            
            current_chunk.append(line)
            current_size += line_size
        
        # Don't forget last chunk
        if current_chunk:
            chunks.append(CodeChunk(
                content='\n'.join(current_chunk),
                start_line=chunk_start,
                end_line=chunk_start + len(current_chunk) - 1,
                chunk_type='block',
                name=None
            ))
        
        return chunks


# ============================================
# 🧪 TEST THE CHUNKER
# ============================================

if __name__ == "__main__":
    # Test code
    test_code = '''
import os

def vulnerable_function(user_input):
    """This function has SQL injection!"""
    query = "SELECT * FROM users WHERE id = " + user_input
    return execute(query)

class UserManager:
    def __init__(self):
        self.users = []
    
    def add_user(self, name):
        self.users.append(name)
    
    def get_user(self, id):
        return self.users[id]

def another_function():
    print("Hello World")
    os.system("ls -la")  # Command injection risk
'''

    print("=" * 50)
    print("Testing Code Chunker")
    print("=" * 50)
    
    chunker = CodeChunker()
    chunks = chunker.chunk_code(test_code)
    
    print(f"\nFound {len(chunks)} chunks:\n")
    
    for i, chunk in enumerate(chunks, 1):
        print(f"--- Chunk {i}: {chunk} ---")
        print(chunk.content[:200] + "..." if len(chunk.content) > 200 else chunk.content)
        print()
