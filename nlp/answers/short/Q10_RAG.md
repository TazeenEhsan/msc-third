# Q10 — RAG (Short)

## Question

A university has thousands of PDF documents containing admission policies, examination regulations, course outlines and academic guidelines. The university wants to build an AI chatbot that answers questions using information from these documents.

A student asks: **"According to the university examination policy, what happens if a student is absent from an examination?"**

The proposed RAG system uses:

- Document Chunking
- Embedding Generation
- Vector Store (Chroma or FAISS)
- Retriever
- LLM Generator

---

## a) Explain Retrieval-Augmented Generation (RAG). Differentiate between a traditional LLM-based chatbot and a RAG-based chatbot in terms of external knowledge access and answer generation.

**Answer:**

RAG **retrieves relevant document chunks**, then the **LLM answers using them** as context.

| | Traditional LLM | RAG |
|---|---|---|
| Knowledge | Training data only | Searches the university PDFs at query time |
| Answer | May hallucinate; generic | Grounded and policy-specific, with citations |
| Updating | Retrain | Re-index the documents |

## b) Describe the complete RAG workflow, starting from PDF document loading to final answer generation. Explain the roles of Chunking, Embedding Generation, Vector Store, Query Embedding and Retrieval.

**Answer:**

1. **Load PDFs:** extract the text.
2. **Chunking:** split into 500-character pieces with 50 overlap. Small pieces give precise retrieval and fit the context window.
3. **Embedding:** chunk to vector (semantic meaning).
4. **Vector store (FAISS / Chroma):** store the vectors for fast similarity search.
5. **Query embedding:** embed the question with the same model.
6. **Retrieval:** take the top-k chunks by cosine similarity.
7. **Generation:** the LLM answers from question + chunks.

![RAG](../images/q10_rag_pipeline.png)

## c) Suppose the university uses Fixed-size Chunking with Chunk Size = 500 characters, Chunk Overlap = 50 characters and Document Length = 2,000 characters. Calculate the approximate number of chunks generated, assuming the first chunk starts at the beginning of the document and the final chunk covers the remaining text.

**Answer:**

$$\text{stride} = 500 - 50 = 450, \qquad N = \left\lceil\frac{2000 - 50}{450}\right\rceil = \lceil 4.33\rceil = \boxed{5}$$
Chunks: 0–500, 450–950, 900–1400, 1350–1850, 1800–2000.
