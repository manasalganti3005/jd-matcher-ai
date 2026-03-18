import pdfplumber
import os

def parse_resume(file_path: str) -> str:
    """Extract text from a resume PDF file."""
    if not os.path.exists(file_path):
        return ""
    
    text = []
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    text.append(extracted)
    except Exception as e:
        print(f"Error parsing PDF: {e}")
        
    return "\n".join(text)
