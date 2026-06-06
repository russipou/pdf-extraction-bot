
"""
PDF Parser Module - Handles extraction of text from PDF files
"""

import pdfplumber
from pathlib import Path
from typing import Dict, List, Optional


class PDFParser:
    """Extracts text and metadata from PDF files."""
    
    def __init__(self, pdf_path: str):
        """
        Initialize the PDF parser.
        
        Args:
            pdf_path: Path to the PDF file
        """
        self.pdf_path = Path(pdf_path)
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        if self.pdf_path.suffix.lower() != '.pdf':
            raise ValueError("File must be a PDF")
    
    def extract_text(self) -> str:
        """
        Extract all text from the PDF.
        
        Returns:
            Combined text from all pages
        """
        full_text = []
        
        with pdfplumber.open(self.pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                text = page.extract_text()
                if text:
                    # Add page marker for reference
                    full_text.append(f"--- PAGE {page_num} ---\n{text}")
        
        return "\n\n".join(full_text)
    
    def extract_by_page(self) -> List[Dict[str, str]]:
        """
        Extract text page by page.
        
        Returns:
            List of dictionaries with page number and text
        """
        pages = []
        
        with pdfplumber.open(self.pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                text = page.extract_text()
                pages.append({
                    "page_number": page_num,
                    "text": text,
                    "length": len(text) if text else 0
                })
        
        return pages
    
    def extract_tables(self) -> List[Dict]:
        """
        Extract tables from PDF.
        
        Returns:
            List of tables found in the PDF
        """
        tables = []
        
        with pdfplumber.open(self.pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                page_tables = page.extract_tables()
                if page_tables:
                    for table_idx, table in enumerate(page_tables):
                        tables.append({
                            "page": page_num,
                            "table_index": table_idx,
                            "data": table
                        })
        
        return tables
    
    def get_metadata(self) -> Dict:
        """
        Extract PDF metadata.
        
        Returns:
            Dictionary with PDF metadata
        """
        with pdfplumber.open(self.pdf_path) as pdf:
            metadata = pdf.metadata or {}
            return {
                "file_name": self.pdf_path.name,
                "file_size_kb": self.pdf_path.stat().st_size / 1024,
                "num_pages": len(pdf.pages),
                "title": metadata.get("Title", "N/A"),
                "author": metadata.get("Author", "N/A"),
                "created": str(metadata.get("CreationDate", "N/A")),
            }
