"""Command-line interface for embd."""

import argparse
import sys
import os
import glob
from .embedder import embed_file, batch_embed
from .store import VectorStore
from .search import search, index_files


def main():
    parser = argparse.ArgumentParser(
        prog="embd",
        description="Local semantic search engine. Index your files and search by meaning.",
    )
    sub = parser.add_subparsers(dest="cmd", help="Commands")

    # index
    idx = sub.add_parser("index", help="Index files for semantic search")
    idx.add_argument("paths", nargs="+", help="Files or directories to index (glob supported)")
    idx.add_argument("--model", default=None, help="Embedding model (default: text-embedding-3-small)")
    idx.add_argument("--db", default=None, help="Vector DB path (default: ~/.embd/vectors.db)")

    # search
    srch = sub.add_parser("search", help="Search indexed files by meaning")
    srch.add_argument("query", help="Natural language search query")
    srch.add_argument("-n", "--top", type=int, default=5, help="Number of results (default: 5)")
    srch.add_argument("--db", default=None, help="Vector DB path")

    # stats
    st = sub.add_parser("stats", help="Show index statistics")
    st.add_argument("--db", default=None, help="Vector DB path")

    # clear
    clr = sub.add_parser("clear", help="Clear all indexed data")
    clr.add_argument("--db", default=None, help="Vector DB path")
    clr.add_argument("--yes", action="store_true", help="Skip confirmation")

    # embed (single)
    emb = sub.add_parser("embed", help="Get embedding for a single file or text")
    emb.add_argument("target", help="File path or text to embed")

    args = parser.parse_args()

    if args.cmd == "index":
        files = []
        for p in args.paths:
            matches = glob.glob(p, recursive=True)
            for m in matches:
                if os.path.isfile(m):
                    files.append(m)
                elif os.path.isdir(m):
                    for root, _, filenames in os.walk(m):
                        for fn in filenames:
                            files.append(os.path.join(root, fn))
        
        if not files:
            print("[embd] No files found.")
            sys.exit(1)
        
        print(f"[embd] Indexing {len(files)} file(s)...")
        n = index_files(files, db_path=args.db, model=args.model)
        print(f"[embd] Done. {n} file(s) indexed.")

    elif args.cmd == "search":
        store = VectorStore(args.db)
        st = store.stats()
        if st["total_vectors"] == 0:
            print("[embd] No indexed data. Run 'embd index <paths>' first.")
            sys.exit(1)
        
        print(f"[embd] Searching {st['unique_files']} file(s) for: {args.query}")
        print()
        results = search(args.query, store=store, top_k=args.top, db_path=args.db)
        for i, (fp, snippet, score) in enumerate(results, 1):
            print(f"{i}. {fp} (score: {score:.3f})")
            if snippet:
                print(f"   {snippet[:120].strip()}")
            print()
        store.close()

    elif args.cmd == "stats":
        store = VectorStore(args.db)
        st = store.stats()
        print(f"Total vectors: {st['total_vectors']}")
        print(f"Unique files:  {st['unique_files']}")
        store.close()

    elif args.cmd == "clear":
        if not args.yes:
            resp = input("Delete all indexed data? [y/N] ").strip().lower()
            if resp != "y":
                print("[embd] Aborted.")
                return
        store = VectorStore(args.db)
        store.clear()
        print("[embd] All data cleared.")
        store.close()

    elif args.cmd == "embed":
        if os.path.isfile(args.target):
            emb = embed_file(args.target)
            print(f"[embd] File: {args.target}")
            print(f"Embedding: [{emb[0]:.6f}, {emb[1]:.6f}, ..., {emb[-1]:.6f}] ({len(emb)} dims)")
        else:
            from .embedder import embed_text
            emb = embed_text(args.target)
            print(f"Embedding: [{emb[0]:.6f}, {emb[1]:.6f}, ..., {emb[-1]:.6f}] ({len(emb)} dims)")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
