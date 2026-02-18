# RAG Search Engine

A Python-based search engine implementation demonstrating keyword search using an Inverted Index.

## Features

- **Inverted Index**: Efficiently maps tokens to documents for fast retrieval.
- **Text Processing**:
    - **Tokenization**: Lowercasing and punctuation removal.
    - **Stopword Removal**: Filters out common words using a custom stopwords list.
    - **Stemming**: Uses PorterStemmer to reduce words to their root form (e.g., "running" -> "run").
- **Persistence**: Index and document map are cached to disk (`cache/`) for quick loading.
- **CLI Interface**: Easy-to-use command line tools for building and searching.

## Project Structure

```
rag_search_engine/
├── cli/
│   ├── keyword_search_cli.py  # Main entry point
│   └── lib/
│       ├── keyword_search.py  # Core indexing & search logic
│       └── search_utils.py    # Data loading helpers
├── data/
│   ├── movies.json            # Dataset (movies)
│   └── stopwords.txt          # List of stopwords
├── cache/                     # Generated index files (ignored by git)
└── README.md
```

## Setup

1.  **Install Dependencies**:
    Ensure you have Python installed. The project uses `uv` for dependency management, but standard pip works too if you have the requirements installed (e.g., `nltk`).

2.  **Data**:
    - `data/movies.json`: Should contain the movie dataset.
    - `data/stopwords.txt`: Should contain the list of stopwords.

## Usage

All commands are run via `cli/keyword_search_cli.py`.

### 1. Build the Index

Before searching, you must build the inverted index. This processes the movie data and saves the index to the `cache/` directory.

```bash
uv run cli/keyword_search_cli.py build
```

**Output:**
```
Index built with <N> unique tokens and <M> documents.
```

### 2. Search

Once the index is built, you can search for movies by keyword. The search is case-insensitive and handles stemming automatically.

```bash
uv run cli/keyword_search_cli.py search "your search query"
```

**Example:**
```bash
uv run cli/keyword_search_cli.py search "brave"
```

**Output:**
```
0: The Call of the Wild
1: The Aryan
2: The Greatest Thing in Life
...
```

## How It Works

1.  **Ingestion**: `movies.json` is loaded.
2.  **Indexing**:
    - Each movie title and description is tokenized.
    - Stopwords are removed.
    - Remaining tokens are stemmed.
    - An inverted index (`token -> {doc_id1, doc_id2, ...}`) is built.
3.  **Search**:
    - The user's query is processed (tokenized, stopped, stemmed).
    - The index is queried for matching documents.
    - Results are returned (currently the first 5 matches).
