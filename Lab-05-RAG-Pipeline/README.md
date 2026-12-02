# Lab sheet 05 - Enhancing a University Knowledge Assistant Using Advanced RAG Architectures

### Included files

- app.py - Streamlit UI
- ingest.py - Ingestion pipeline
- rag_pipeline.py - Build context from retrieved chunks & gen responses
- group_activity_RAG.py - BM25 index, vector search, RRF fusion, reranker
  <br>

- chroma_db - vector database of RAG
- data/ - store pdf used by RAG
- eval/ - evaluation pipeline
- rag_env - virtual environment used
- requirements.txt

## How to run

```powershell

# Activate vitual env
.\rag_env\Scripts\Activate.ps1

# One-time dependency (already installed)
pip install rank-bm25

# Run the app
streamlit run app.py
```

# Group activity - Advanced RAG architecture: Hybrid retrieval and reranking

![alt text](screenshots/architecture.jpg)

## Objective - To improve basic university RAG to an advanced RAG

- Basic RAG - developed using Python, LangChain, ChromaDB, Ollama, Streamlit, fixed-size text chunking, dense vector retrieval, and a top-k similarity search mechanism.

- Advanced RAG - supports uploading university
  PDF documents and answering questions using retrieved document content

Addressing the limitations of Basic RAG, hybrid RAG was designed & evaluated using:

- Dense vector retrieval
- BM25 lexical retrieval
- RRF (Reciprocal rank fusion)
- Cross encode reranking

# System architecture

## Tech stack

- UI: Streamlit
- LLm - Llama 3.2 3B (Ollama)
- Embedding model - Qwen 3 Ebedding 0.6B
- Framework - Langchain
- Vector DB - ChromaDB
- PDF reader - PyMuPDF
- Lexicak search - BM25
- Fusion method - Cross encode (MS MARCO MiniLM)

## Enviroment setup

Python virtual environment was created - rag_env and requirements.txt including all libraries

# Basic RAG

University assistant basic RAG that can :

- upload PDFs
- auto ingest and index docs
- strore doc embedding
- user queries
- view rerieved sources

## Ingestion pipeline - ingest.py

- process uploaded PDFs
- each uploaad is verfified before processing
- PyMuPDF extract text from uploads
- documents are divided into overlapping chunks
  - chunk_size = 1000
  - chunk_overlap = 150
- embeddings are created
  - qwen3-embedding:0.6b
- chunks stored in chroma_db
- SHA-256 pevent duplicate doc indexing

## Stramlit app - app.py

- user interface development
- upload multiple docs at the same time
- uploads are automatically indexed
- stored PDF visibe through sidebar to user
- assistant support questions/session history/source display/ evidence based answers

![alt text](screenshots/image.png)
![alt text](screenshots/app1.png)

## Basic vector retrieval - rag_pipeline.py

- top semantically similar chunks retrieved to generate responses.
  - vectorstore.similarity_search()
  - config --> k=10

# Advanced RAG

- Objective: improve retrieval quality, BM25 retrieval

## Hybrid Retrieval - group_activity_RAG.py

- vector retrieval - dense embedding capture semantic
- BM25 retrieval - retrieve exact keyword macth
- Reciprocal Rank Fusion (RRF) - combine results from vectore retrieval and BM25 retrieval
  - Benefits:
    - combine strength of both retrievals
    - reduce retrieval bias
    - improved rank robustness

- Cross encoder reranking - evaluate query-doc relevance by scoring retrieved chunks and selecting the most relevant results
  - used - cross-encoder/ms-marco-MiniLM-L-6-v2

## LLM based answer generation - rag_pipeline.py

- retrieved context turned to structured prompt
- Prompt rules:
  - answer only retrieved docs
  - do not hallucinate information
  - cite sources
  - explain conflicting information
  - reject unsupported answers

- Answer generated from: Llama 3.2 3B through Ollama

## Evaluation - evaluate.py

```powershell

# Activate vitual env
.\rag_env\Scripts\Activate.ps1

# Run evaluation
python eval\evaluate.py
```

Seperate eval folder created.

- eval/questions.json - evaluation set including 25 questions with gold pages and answer keywords
  <br>

  ![alt text](screenshots/image3.png)

- eval/evaluate.py - run all modes over test set
  <br>

  ![alt text](screenshots/eval_6.png)

- eval/results.json - outputs of evaluate.py
  <br>

  ![alt text](screenshots/image2.png)

- Evaluation set - independant test set with 25 related questions
- Each question have - ground truth pages/ expected keywords/ refrence evidence

## Retrieval metrics

- Recall@5 measure if correct page was retrieved within top 5 results

- MRR measures how highly first correct result appears

- Answer correctness checks generated answers automatically using expected keyword groups

- Latency measure retrieval time, generation time, total response time

## Experimental results

| Mode          | Recall@5 | MRR   | Correctness | Retrieval ms | Generation ms | Total ms |
| ------------- | -------- | ----- | ----------- | ------------ | ------------- | -------- |
| vector        | 0.880    | 0.718 | 68.0%       | 1177.6       | 14831.5       | 16011.1  |
| vector_rerank | 0.960    | 0.846 | 72.0%       | 5395.1       | 86017.3       | 91419.9  |
| bm25          | 0.940    | 0.831 | 76.0%       | 734.1        | 13544.4       | 14286.3  |
| hybrid        | 0.870    | 0.824 | 68.0%       | 2305.8       | 91894.0       | 94208.8  |
| hybrid_rerank | 0.940    | 0.845 | 76.0%       | 3909.6       | 51216.0       | 55132.0  |

- Vector retrieval achieved a good semantic search performance and successfully retrieved information for most questions
- BM25 displayed a strong performance with exact academic terms
- Vector + rerank achieved highest recall@5(0.96) and it was the most effective retrieval mechanism
- Vector + Rerank and Hybrid + rerank achieved highest MRR scores of 0.846 and 0.845 respectively
- BM25 and Hybrid + rerank achieved highest answer correctness
- Hybrid retrieval alone did not outperform BM25 or Vector retrieval
- Cross Encoder reanking significantly improved ranking quality
- BM25 was the fastest retrieval approach
- Reranking resulted in additional latency

## Streamlit app results:

### Que 01:

![alt text](screenshots/app2.png)
![alt text](screenshots/app3.png)

### Que 02:

![alt text](screenshots/app4.png)
![alt text](screenshots/app5.png)

## Observations

- Dense vectors were good for semantically similar questions in evaluation set
- BM25 performed well with exact keyword matches
- RRF combined BM25 and vector retrieval succesddully but did not consistently improve response quality.
- Cross encoder reranking improved retrieval quality
- Highest Reacll@5 was achieved by Vector + rerank
- Highest answer correctness was obtained by Vector + rerank and BM25
- Reranking improved retrieval effectiveness but increased latency of responses as well
- Retrieval quality directly impacted final answer quality in RAG.

## Leaning outcomes

- To build a complete RAG pipeline with LangChain, Ollama, ChromaDB
- Generating and storing embedding using Qwen3
- Perform semantic, lexical and hybrid retrieval
- Apply Cross encoder reanking
- Understand trade offs between retrieval accuracy and computational cost
