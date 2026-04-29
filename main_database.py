"""
main_database.py
────────────────
Run this ONCE to build the Chroma vectorstore from your PDF.
After this, use main.py (CLI) or app.py (Streamlit UI) to query it.

Usage:
    python main_database.py
"""

import os
import shutil
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_mistralai import MistralAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

PDF_PATH    = "Sample Data/GRU.pdf"   # ← change this to your PDF path
PERSIST_DIR = "chroma_db"

if os.path.exists(PERSIST_DIR):
    confirm = input(
        f"⚠  '{PERSIST_DIR}' already exists. Overwrite it? (y/n): "
    ).strip().lower()
    if confirm != "y":
        print("Aborted. Existing database kept.")
        exit()
    shutil.rmtree(PERSIST_DIR)
    print(f"Deleted old '{PERSIST_DIR}'.")


print(f"\nLoading PDF: {PDF_PATH}")
loader = PyPDFLoader(PDF_PATH)
docs   = loader.load()
print(f"  → {len(docs)} pages loaded")


docs = [d for d in docs if len(d.page_content.strip()) > 200]
print(f"  → {len(docs)} pages after filtering short pages")

print("\nSplitting into chunks…")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1500,
    chunk_overlap=300,
)
chunks = splitter.split_documents(docs)


chunks = [c for c in chunks if len(c.page_content.strip()) > 150]
print(f"  → {len(chunks)} chunks created")

print("\nEmbedding chunks with Mistral (this may take a moment)…")
embedding_model = MistralAIEmbeddings(model="mistral-embed")

vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    persist_directory=PERSIST_DIR,
)

print(f"\n✓ Done! Vectorstore saved to '{PERSIST_DIR}'")
print("  You can now run:  python main.py  or  streamlit run app.py")