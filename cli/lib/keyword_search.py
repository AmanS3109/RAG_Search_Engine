from lib.search_utils import load_movies, load_stopwords, CACHE_PATH
import string
from nltk.stem import PorterStemmer
from collections import defaultdict
from pathlib import Path
import pickle
import os

stemmer = PorterStemmer()

class InvertedIndex:
    def __init__(self):
        self.index = defaultdict(set)  # doc_token = {doc_id1, doc_id2, ...}
        self.docmap = {}  # map doc_id = doc
        self.index_path = CACHE_PATH / "index.pkl"
        self.docmap_path = CACHE_PATH / "docmap.pkl"

    def __add_document(self, doc_id, text):
        doc_toks = tokenize_text(text)
        for tok in set(doc_toks):
            self.index[tok].add(doc_id)

    def get_documents(self, terms):
        return sorted(list(self.index[terms]))

    def build(self):
        movies = load_movies()
        for movie in movies:
            doc_id = movie["id"]
            text = f"{movie['title']} {movie['description']}"
            self.__add_document(doc_id, text)
            self.docmap[doc_id] = movie

    def save(self):
        # create cache directory if it doesn't exist
        os.makedirs(CACHE_PATH, exist_ok=True)
        with open(self.index_path, "wb") as f:
            pickle.dump(self.index, f)
        with open(self.docmap_path, "wb") as f:
            pickle.dump(self.docmap, f)

    def load(self):
        with open(self.index_path, "rb") as f:
            self.index = pickle.load(f)
        with open(self.docmap_path, "rb") as f:
            self.docmap = pickle.load(f)

def build_command():
    idx = InvertedIndex()
    idx.build()
    idx.save()

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

def tokenize_text(text):
    text = clean_text(text)
    stopwords = load_stopwords()
    res = []
    def _filter(tok):
        if tok and tok not in stopwords:
            return True
        else:
            return False
    for tok in text.split():
        if _filter(tok):
            tok = stemmer.stem(tok)
            res.append(tok)
    return res

def has_matching_token(query_toks, movie_toks):
    for query_tok in query_toks:
        for movie_tok in movie_toks:
            if query_tok == movie_tok:
                return True
    return False

def search_command(query: str, n_results=5):

    movies = load_movies()
    idx = InvertedIndex()
    idx.load()

    seen, results = set(), []

    query_toks = tokenize_text(query)
    
    for qt in query_toks:
        matching_docs_ids = idx.get_documents(qt)
        for matching_doc_id in matching_docs_ids:
            if matching_doc_id in seen:
                continue
            seen.add(matching_doc_id)
            matching_doc = idx.docmap[matching_doc_id]
            results.append(matching_doc)

            if len(results) >= n_results:
                return results
    return results    