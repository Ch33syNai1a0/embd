"""SQLite-backed vector store for embeddings."""

import json
import sqlite3
import math
import os


class VectorStore:
    """Local vector database using SQLite for storage.
    
    Stores file paths, text snippets, and their embedding vectors.
    Supports cosine similarity search.
    """

    def __init__(self, db_path=None):
        if db_path is None:
            db_path = os.path.join(os.path.expanduser("~"), ".embd", "vectors.db")
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self._init_db()

    def _init_db(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS vectors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filepath TEXT NOT NULL,
                snippet TEXT,
                embedding TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_filepath ON vectors(filepath)
        """)
        self.conn.commit()

    def add(self, filepath, embedding, snippet=None):
        """Add an embedding to the store.
        
        Args:
            filepath: Source file path.
            embedding: List of floats (the embedding vector).
            snippet: Optional text snippet.
        """
        emb_json = json.dumps(embedding)
        self.conn.execute(
            "INSERT INTO vectors (filepath, snippet, embedding) VALUES (?, ?, ?)",
            (filepath, snippet, emb_json),
        )
        self.conn.commit()

    def add_batch(self, items):
        """Add multiple embeddings at once.
        
        Args:
            items: List of (filepath, embedding, snippet) tuples.
        """
        for fp, emb, snippet in items:
            self.add(fp, emb, snippet)

    def _cosine_similarity(self, a, b):
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = math.sqrt(sum(x * x for x in a))
        norm_b = math.sqrt(sum(x * x for x in b))
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot / (norm_a * norm_b)

    def search(self, query_embedding, top_k=5):
        """Search for the most similar embeddings.
        
        Args:
            query_embedding: The query vector.
            top_k: Number of results to return.
        
        Returns:
            List of (filepath, snippet, score) tuples sorted by similarity.
        """
        cursor = self.conn.execute("SELECT filepath, snippet, embedding FROM vectors")
        results = []
        for filepath, snippet, emb_json in cursor:
            emb = json.loads(emb_json)
            score = self._cosine_similarity(query_embedding, emb)
            results.append((filepath, snippet, score))
        
        results.sort(key=lambda x: x[2], reverse=True)
        return results[:top_k]

    def stats(self):
        """Return store statistics."""
        count = self.conn.execute("SELECT COUNT(*) FROM vectors").fetchone()[0]
        files = self.conn.execute(
            "SELECT COUNT(DISTINCT filepath) FROM vectors"
        ).fetchone()[0]
        return {"total_vectors": count, "unique_files": files}

    def clear(self):
        """Delete all vectors from the store."""
        self.conn.execute("DELETE FROM vectors")
        self.conn.commit()

    def close(self):
        self.conn.close()
