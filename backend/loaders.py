import os
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader

def load_file(file_path):
    """
    Detects file extension and returns the loaded documents.
    """
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == ".pdf":
        loader = PyPDFLoader(file_path)
    elif ext == ".docx":
        loader = Docx2txtLoader(file_path)
    elif ext == ".txt":
        loader = TextLoader(file_path)
    else:
        return []
        
    try:
        return loader.load()
    except Exception as e:
        # Graceful failure for problematic files (like your original .doc)
        print(f"ERROR during file load: {e}")
        return []