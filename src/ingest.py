
import chromadb
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
from pathlib import Path


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "chroma_db"

DATA_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# CHUNK SETTINGS
# --------------------------------------------------

CHUNK_SIZE = 500
CHUNK_OVERLAP = 80


# --------------------------------------------------
# EMBEDDING MODEL
# --------------------------------------------------

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")


# --------------------------------------------------
# CHROMADB CONNECTION
# --------------------------------------------------

client = chromadb.PersistentClient(path=str(DB_DIR))

collection = client.get_or_create_collection(
    name="ai_ml_documents",
    metadata={"hnsw:space": "cosine"}
)


# --------------------------------------------------
# PDF TEXT EXTRACTION
# --------------------------------------------------

def extract_pdf_text(pdf_path):
    """Extract text from a PDF page by page."""

    reader = PdfReader(str(pdf_path))

    if reader.is_encrypted:
        raise ValueError("This PDF is password-protected.")

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():

            pages.append({
                "text": text,
                "page": page_number
            })

    return pages


# --------------------------------------------------
# TEXT CHUNKING
# --------------------------------------------------

def chunk_text(text, chunk_size=CHUNK_SIZE,
               overlap=CHUNK_OVERLAP):
    """Split text into overlapping word-based chunks."""

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks


# --------------------------------------------------
# SINGLE PDF INGESTION
# --------------------------------------------------

def ingest_single_pdf(pdf_path):
    """Process one uploaded PDF and store it in ChromaDB."""

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    print(f"Processing PDF: {pdf_path.name}")

    pages = extract_pdf_text(pdf_path)

    all_chunks = []
    all_metadata = []
    all_ids = []

    for page_data in pages:

        chunks = chunk_text(page_data["text"])

        for chunk_index, chunk in enumerate(chunks):

            chunk_id = (
                f"{pdf_path.stem}_"
                f"page_{page_data['page']}_"
                f"chunk_{chunk_index}"
            )

            all_chunks.append(chunk)

            all_metadata.append({
                "source": pdf_path.name,
                "page": page_data["page"],
                "chunk_index": chunk_index
            })

            all_ids.append(chunk_id)

    if not all_chunks:
        raise ValueError(
            "No readable text found in this PDF. "
            "It may be a scanned PDF."
        )

    # Generate embeddings before replacing existing records.
    embeddings = model.encode(
        all_chunks,
        show_progress_bar=False,
        convert_to_numpy=True
    )

    # Replace older indexed chunks with the same filename.
    collection.delete(
        where={"source": pdf_path.name}
    )

    collection.upsert(
        ids=all_ids,
        documents=all_chunks,
        metadatas=all_metadata,
        embeddings=embeddings.tolist()
    )

    print(f"Successfully indexed: {pdf_path.name}")

    return {
        "filename": pdf_path.name,
        "pages": len(pages),
        "chunks": len(all_chunks)
    }


# --------------------------------------------------
# INGEST ALL PDF DOCUMENTS
# --------------------------------------------------

def ingest_documents():
    """Process all PDFs in the data folder."""

    pdf_files = list(DATA_DIR.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found in the data folder!")
        return

    total_chunks = 0

    for pdf_path in pdf_files:

        try:

            result = ingest_single_pdf(pdf_path)

            total_chunks += result["chunks"]

            print(
                f"Processed {result['filename']} | "
                f"Pages: {result['pages']} | "
                f"Chunks: {result['chunks']}"
            )

        except Exception as error:

            print(
                f"Could not process {pdf_path.name}: {error}"
            )

    print("\nINGESTION COMPLETED!")
    print("Total chunks stored:", collection.count())


# --------------------------------------------------
# MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":
    ingest_documents()
