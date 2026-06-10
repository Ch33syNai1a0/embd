"""embd - Local semantic search engine powered by embeddings.

Index your files and search by meaning, not keywords.
Uses OpenAI embeddings (or any compatible API) with local SQLite storage.
"""

__version__ = "0.1.0"
__author__ = "Ch33syNai1a0"

from .embedder import embed_text, embed_file, batch_embed
from .store import VectorStore
from .search import search

__all__ = ["__version__", "embed_text", "embed_file", "batch_embed", "VectorStore", "search"]
