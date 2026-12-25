# Question 10 — Retrieval-Augmented Generation (RAG) Chatbot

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

**Retrieval-Augmented Generation (RAG)** combines a **retriever** (search over an external knowledge base) with an **LLM generator**. Before answering, the system **retrieves the most relevant passages** from the documents and gives them to the LLM **as context**. The answer is therefore **grounded in real sources**, not only in what the model memorised during training.

$$\text{Answer} = \text{LLM}\big(\text{Question} + \text{Retrieved relevant chunks}\big)$$

| Aspect | Traditional LLM chatbot | RAG-based chatbot |
|---|---|---|
| **External knowledge access** | None. Relies only on **parametric memory** (the training data) | **Searches the university's own PDFs** at query time through a vector store |
| **Knowledge freshness** | Frozen at the training cut-off; knows nothing of the university's private policies | Always **up to date**: add or replace a PDF, re-index, and no retraining is needed |
| **Answer generation** | Generated from general patterns, so it may **hallucinate** a plausible but wrong policy | Generated **from the retrieved text**, so it is factual and specific |
| **Source / citations** | Cannot cite sources | Can **cite the document and section** (e.g. "Exam Policy §4.2") |
| **Domain specificity** | Generic answers | Institution-specific answers |
| **Cost to update** | Fine-tuning or retraining (expensive) | Re-index the documents (cheap) |

For this question a normal LLM would *guess* a general rule. The RAG bot answers with the **university's actual rule** (e.g. "absent without a valid reason → zero / F grade; with medical proof → may apply for a make-up exam within X days"), quoted from the policy PDF.

---

## b) Describe the complete RAG workflow, starting from PDF document loading to final answer generation. Explain the roles of Chunking, Embedding Generation, Vector Store, Query Embedding and Retrieval.

**Answer:**

![RAG pipeline](../images/q10_rag_pipeline.png)

### Phase 1: Indexing (offline, done once)
1. **Document loading:** a PDF loader (e.g. PyPDFLoader) extracts text and metadata (file name, page) from the thousands of PDFs.
2. **Chunking:** each long document is split into small, overlapping pieces (e.g. 500 characters with 50 overlap).
   - *Role:* LLMs have a limited context window, and small chunks give **precise retrieval**. The overlap keeps sentences that cross a boundary from losing context.
3. **Embedding generation:** each chunk is converted into a dense vector by an embedding model (e.g. Sentence-BERT, OpenAI embeddings).
   - *Role:* captures **semantic meaning**. "Absent from exam" and "missed the examination" get similar vectors even with different words.
4. **Vector store (FAISS / Chroma):** all chunk vectors are stored together with their text and metadata.
   - *Role:* a database built for **fast similarity search** over millions of vectors.

### Phase 2: Querying (online, for every question)
5. **Query embedding:** the student's question is embedded with the **same embedding model**, so it lives in the same vector space as the chunks.
   - *Role:* lets the system compare the question and the chunks by meaning.
6. **Retrieval:** the retriever finds the **top-k most similar chunks** (e.g. k = 3–5) using cosine similarity:
   $$\text{sim}(q, d) = \frac{q \cdot d}{\lVert q\rVert \times \lVert d\rVert}$$
   - *Role:* selects only the relevant policy text (e.g. the "Absence from Examination" clause) out of thousands of pages.
7. **Prompt augmentation:** the retrieved chunks and the question are combined into a prompt: *"Answer using only the context below. Context: … Question: …"*
8. **LLM generation:** the LLM reads the context and writes a **grounded, natural-language answer**, optionally citing the source document.

---

## c) Suppose the university uses Fixed-size Chunking with Chunk Size = 500 characters, Chunk Overlap = 50 characters and Document Length = 2,000 characters. Calculate the approximate number of chunks generated, assuming the first chunk starts at the beginning of the document and the final chunk covers the remaining text.

**Answer:**

Given chunk size $S = 500$, overlap $O = 50$, document length $L = 2000$.

**Step (stride)** = the distance between the starts of consecutive chunks:

$$\text{stride} = S - O = 500 - 50 = 450$$

**Number of chunks:**

$$N = \left\lceil \frac{L - O}{S - O} \right\rceil = \left\lceil \frac{2000 - 50}{450} \right\rceil = \lceil 4.33 \rceil = \boxed{5 \text{ chunks}}$$

**Check by listing the chunks:**

| Chunk | Start | End | Length |
|---|---|---|---|
| C1 | 0 | 500 | 500 |
| C2 | 450 | 950 | 500 |
| C3 | 900 | 1400 | 500 |
| C4 | 1350 | 1850 | 500 |
| C5 | 1800 | 2000 | 200 (remaining text) |

![Chunking diagram](../images/q10_chunking.png)

Four full chunks cover up to character 1850. The remaining 150 characters (1850–2000) need a **fifth, partial chunk**, so the answer is **≈ 5 chunks**.
