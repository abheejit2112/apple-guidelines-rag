# Apple App Store Guidelines RAG

A lightweight, self-contained, local Retrieval-Augmented Generation (RAG) CLI tool for querying the **Apple App Store Review & Submission Guidelines** (Sections 1–5) using pure Python—no external vector databases, API keys, or third-party dependencies required.

## Features

- **172 Structured Guideline Chunks:** Covers Sections 1 through 5 (Safety, Performance, Business/IAP, Design & Minimum Functionality, and Legal & Privacy) embedded directly inside the Python script.
- **Custom NLP Normalization:** Applies conversational stopword filtering, suffix stemming, and domain-specific synonym normalization (`QUERY_SYNONYMS`) so everyday developer and QA phrasing matches official Apple terminology.
- **Anti-Hallucination Similarity Threshold (`0.25`):** Computes Bag-of-Words cosine similarity and blocks low-confidence matches rather than returning misleading rules.
- **Platform Guard:** Explicitly detects non-Apple platform queries (such as Google Play, Android, `.apk`, or `.aab`) and clarifies scope immediately.
- **Zero External Dependencies:** Built entirely with Python's standard library (`math`, `re`, `collections`).

## Quickstart

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/abheejit2112/apple-guidelines-rag.git](https://github.com/abheejit2112/apple-guidelines-rag.git)
   cd apple-guidelines-rag

Bash
python final_apple_appstore_guidelines.py


Ask a question 
Plain text
Ask Apple Guidelines > explain me regarding Design Copy Cat


How It Works
In-Memory Chunking (load_and_chunk_guidelines): Parses GUIDELINES_CONTENT by section header and rule bullet into 172 searchable chunks tagged with section metadata.

Text Vectorization (normalize_query, stem, text_to_vec): Normalizes multi-word phrases via QUERY_SYNONYMS, removes conversational and grammatical STOPWORDS, stems tokens, and builds a term-frequency Counter vector.

Retrieval & Guardrails (ask_rag):

Checks for non-Apple platform keywords (OTHER_PLATFORM_KEYWORDS).

Ranks chunks by cosine_sim and filters results below threshold=0.25.

Outputs the top matching guideline chunks and a grounded response.

Customization
Add synonyms: Update QUERY_SYNONYMS in final_apple_appstore_guidelines.py to map new phrasing variants to canonical guideline terms.

Filter extra filler words: Add conversational terms to STOPWORDS to keep query vector magnitudes focused on meaningful keywords.

Adjust strictness: Modify threshold=0.25 or top_k=2 in ask_rag(...).