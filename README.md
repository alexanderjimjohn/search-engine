# Search Engine and Ranking System

A basic search engine that indexes documents and ranks search results using TF-IDF scoring.

## Features

Indexes documents and builds an inverted index for fast searching. Uses TF-IDF (Term Frequency-Inverse Document Frequency) to rank results. Returns the most relevant documents for a given query.

## Usage

Run the search engine:

```
python search_engine.py
```

The program indexes sample documents and demonstrates searching with different queries. You can modify it to add your own documents.

## How it works

The engine builds an inverted index that maps words to the documents containing them. When you search, it calculates TF-IDF scores for each document. TF-IDF gives higher scores to words that appear frequently in a document but rarely across all documents.

