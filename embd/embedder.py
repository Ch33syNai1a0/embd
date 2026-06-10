
"""Generate text embeddings using OpenAI-compatible APIs."""

import os
import json
import urllib.request
import urllib.error


def _get_embedding(text, model="text-embedding-3-small"):
    """Get embedding vector for a single text via OpenAI API."""
    api_key = os.environ.get("OPENAI_API_KEY")
    api_base = os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1")

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY environment variable is not set.")

    body = json.dumps({
        "model": model,
        "input": text,
    }).encode("utf-8")

    req = urllib.request.Request(
        f"{api_base}/embeddings",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
    )

    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["data"][0]["embedding"]
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"API error {e.code}: {body}")


def embed_text(text, model=None):
    """Generate embedding for a text string.
    
    Args:
        text: The text to embed.
        model: OpenAI embedding model name (default: text-embedding-3-small).
    
    Returns:
        List of floats representing the embedding vector.
    """
    model = model or os.environ.get("EMBD_MODEL", "text-embedding-3-small")
    return _get_embedding(text, model)


def embed_file(filepath, model=None):
    """Generate embedding for the contents of a file.
    
    Args:
        filepath: Path to a text file.
        model: OpenAI embedding model name.
    
    Returns:
        List of floats representing the embedding vector.
    """
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
    except UnicodeDecodeError:
        with open(filepath, "r", encoding="latin-1", errors="replace") as f:
            content = f.read()
    
    # Truncate very long files
    if len(content) > 8000:
        content = content[:8000]
    
    return _get_embedding(content, model)


def batch_embed(filepaths, model=None):
    """Generate embeddings for multiple files.
    
    Args:
        filepaths: List of file paths.
        model: OpenAI embedding model name.
    
    Returns:
        List of (filepath, embedding) tuples.
    """
    results = []
    for fp in filepaths:
        try:
            emb = embed_file(fp, model)
            results.append((fp, emb))
        except Exception as e:
            print(f"[embd] Warning: skipping {fp}: {e}")
    return results
