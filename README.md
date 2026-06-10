# embd

> Local semantic search engine — index your files and search by meaning, not keywords.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/status-active-brightgreen.svg)](https://github.com/Ch33syNai1a0/embd)

---

## What is embd?

**embd** turns your local files into a semantic search engine. Point it at a directory,
it generates embeddings via OpenAI API, stores them in a local SQLite database, and lets
you search by meaning — find files about "error handling patterns" without knowing the
exact filename or keywords.

```
$ embd index ./notes/

[embd] Indexing 47 file(s)...
[embd] Indexed: ./notes/python-tips.md
[embd] Indexed: ./notes/project-ideas.md
[embd] Done. 47 file(s) indexed.

$ embd search "how to handle errors gracefully in async code"

[embd] Searching 47 file(s) for: how to handle errors gracefully in async code

1. ./notes/python-tips.md (score: 0.872)
   # Python Tips ## Error Handling Use try/except with specific exceptions...

2. ./notes/async-patterns.md (score: 0.814)
   # Async Patterns ## Graceful Shutdown Always wrap your main coroutine...
```

## Quick Start

```bash
# 1. Set your OpenAI API key
setx OPENAI_API_KEY "sk-your-key-here"

# 2. Install embd
pip install -e .

# 3. Index some files
embd index ./my-notes/

# 4. Search by meaning
embd search "deployment best practices"
```

## Features

- **Semantic Search** — search files by meaning, not exact keywords
- **Local Storage** — all data stays on your machine in a SQLite database
- **Multi-file Indexing** — index single files, directories, or glob patterns
- **Zero Dependencies** — uses only Python standard library + OpenAI API
- **Flexible Backend** — works with any OpenAI-compatible embeddings API
- **Index Stats** — check how many files and vectors are in your store

## Installation

```bash
git clone https://github.com/Ch33syNai1a0/embd.git
cd embd
pip install -e .
```

### Requirements

- Python 3.8 or higher
- OpenAI API key (set via `OPENAI_API_KEY`)

## Usage

```bash
# Index a single file
embd index ./document.md

# Index a directory recursively
embd index ./notes/

# Index with glob pattern
embd index "./docs/*.md"

# Search indexed files (top 5 results)
embd search "database connection pooling"

# Search with more results
embd search "API design" -n 10

# View index statistics
embd stats

# Get embedding for a specific file
embd embed ./document.md

# Get embedding for arbitrary text
embd embed "Hello, world!"

# Clear all indexed data
embd clear
```

## Configuration

| Variable | Description | Default |
|---|---|---|
| `OPENAI_API_KEY` | OpenAI API key | Required |
| `OPENAI_API_BASE` | API base URL (for Ollama etc.) | `https://api.openai.com/v1` |
| `EMBD_MODEL` | Embedding model | `text-embedding-3-small` |

## How It Works

1. **Index**: files are read, truncated to 8K chars if needed, sent to OpenAI embeddings API
2. **Store**: embeddings are saved as JSON in a local SQLite database at `~/.embd/vectors.db`
3. **Search**: your query is embedded, then cosine similarity is computed against all stored vectors
4. **Results**: top-K matches are returned with file paths, snippets, and similarity scores

## Project Structure

```
embd/
    embd/
        __init__.py    # Package exports
        cli.py         # CLI interface (argparse subcommands)
        embedder.py    # OpenAI embeddings API client
        store.py       # SQLite vector database
        search.py      # Semantic search logic
    setup.py           # Package config
    README.md
    LICENSE
```

## License

MIT — see [LICENSE](LICENSE).
