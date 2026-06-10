"""Semantic search over indexed files."""

from .embedder import embed_text
from .store import VectorStore


def search(query, store=None, top_k=5, db_path=None):
    """Search indexed files by semantic similarity.
    
    Args:
        query: Natural language search query.
        store: Optional existing VectorStore instance.
        top_k: Number of results to return.
        db_path: Path to the vector database.
    
    Returns:
        List of (filepath, snippet, score) tuples.
    """
    store = store or VectorStore(db_path)
    query_emb = embed_text(query)
    return store.search(query_emb, top_k)


def index_files(filepaths, store=None, db_path=None, model=None):
    """Generate embeddings for files and add them to the store.
    
    Args:
        filepaths: List of file paths to index.
        store: Optional existing VectorStore instance.
        db_path: Path to the vector database.
        model: Embedding model name.
    
    Returns:
        Number of files successfully indexed.
    """
    from .embedder import embed_file
    
    store = store or VectorStore(db_path)
    count = 0
    for fp in filepaths:
        try:
            # Read a snippet for context
            try:
                with open(fp, "r", encoding="utf-8") as f:
                    snippet = f.read(500)
            except (UnicodeDecodeError, IOError):
                snippet = ""
            
            emb = embed_file(fp, model)
            store.add(fp, emb, snippet[:500] if snippet else None)
            count += 1
            print(f"[embd] Indexed: {fp}")
        except Exception as e:
            print(f"[embd] Skipping {fp}: {e}")
    return count
