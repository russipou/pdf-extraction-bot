"""
Medical PDF Parser - Extracts medical document information
"""

import pdfplumber
from pathlib import Path
from typing import Dict, List, Optional


class MedicalPDFParser:
    """Extracts text and metadata from medical PDFs."""
    
    def __init__(self, pdf_path: str):
        """Initialize the medical PDF parser."""
        self.pdf_path = Path(pdf_path)
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        if self.pdf_path.suffix.lower() != '.pdf':
            raise ValueError("File must be a PDF")
    
    def extract_full_text(self) -> str:
        """Extract all text from the PDF."""
        full_text = []
        
        with pdfplumber.open(self.pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                text = page.extract_text()
                if text:
                    full_text.append(f"--- PAGE {page_num} ---\n{text}")
        
        return "\n\n".join(full_text)
    
    def extract_by_page(self) -> List[Dict[str, str]]:
        """Extract text page by page."""
        pages = []
        
        with pdfplumber.open(self.pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                text = page.extract_text()
                pages.append({
                    "page_number": page_num,
                    "text": text if text else "",
                    "length": len(text) if text else 0
                })
        
        return pages
    
    def get_metadata(self) -> Dict:
        """Extract PDF metadata."""
        with pdfplumber.open(self.pdf_path) as pdf:
            metadata = pdf.metadata or {}
            return {
                "file_name": self.pdf_path.name,
                "file_size_kb": round(self.pdf_path.stat().st_size / 1024, 2),
                "num_pages": len(pdf.pages),
                "title": metadata.get("Title", "N/A"),
            }
