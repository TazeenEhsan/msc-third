# Q10: Retrieval-Augmented Generation (RAG)

> **Draw in the exam?** **Strongly recommended** for (b): RAG workflow. Skip for (a) and (c).

**Scenario:** A university has thousands of PDF documents containing admission policies, examination regulations, course outlines and academic guidelines. The university wants to build an AI chatbot that answers questions using information from these documents.

A student asks: **"According to the university examination policy, what happens if a student is absent from an examination?"**

The proposed RAG system uses: Document Chunking, Embedding Generation, Vector Store (Chroma or FAISS), Retriever, LLM Generator.

---

## a) Explain Retrieval-Augmented Generation (RAG). Differentiate between a traditional LLM-based chatbot and a RAG-based chatbot in terms of external knowledge access and answer generation.

### Ans

**Retrieval-Augmented Generation (RAG)** is a method that first **finds relevant information** from external documents and then gives it to an **LLM to write the answer**. So the answer is based on real documents, not only on the model's training data.

| Point | Traditional LLM chatbot | RAG chatbot |
|---|---|---|
| **External knowledge access** | No access; uses only its training data | Searches the university's PDF documents |
| **Answer generation** | From memory; may guess or hallucinate | From the retrieved text; more accurate |
| **Updating** | Needs retraining or fine-tuning | Just add the new PDF and index it |
| **Source** | Usually cannot show the source | Can show the document and page |

**Example:** For the absent-student question, a traditional LLM may guess a general rule. The RAG chatbot finds the university's examination policy and answers from it.

### Explanation / exam prep

- **Easy way to think about it:** traditional LLM = **closed-book** exam. RAG = **open-book** exam.
- **Memory trick:** **R**etrieve (find) → **A**ugment (add to the prompt) → **G**enerate (write).
- **Hallucination** = the AI confidently gives false information. RAG reduces it but does not remove it completely.

---

## b) Describe the complete RAG workflow, starting from PDF document loading to final answer generation. Explain the roles of Chunking, Embedding Generation, Vector Store, Query Embedding and Retrieval.

### Ans

**Phase 1: Prepare the documents (done once)**
1. **Document loading:** extract the text from the PDFs.
2. **Chunking:** divide long documents into small parts. This makes the search more accurate and fits the LLM's input limit.
3. **Embedding generation:** change each chunk into a vector (a list of numbers) that represents its meaning.
4. **Vector store:** save the vectors in Chroma or FAISS, so that similar vectors can be found quickly.

**Phase 2: Answer the question (done for every question)**

5. **Query embedding:** change the student's question into a vector using the **same embedding model**.
6. **Retrieval:** compare the question vector with the chunk vectors and select the most similar chunks (top-k), for example the "Absence from Examination" section.
7. **Prompt creation:** put the question and the retrieved chunks together.
8. **Answer generation:** the LLM reads them and writes the final answer.

**Diagram:**

```
PHASE 1:  PDFs ─▶ Chunking ─▶ Embedding ─▶ [ Vector Store ]
                                                  │
                                                  ▼
PHASE 2:  Question ─▶ Query Embedding ─▶ Retrieval (top-k chunks)
                                                  │
                                                  ▼
          Answer ◀── LLM ◀── Prompt (question + chunks)
```

### Explanation / exam prep

![RAG pipeline](../images/q10_rag_pipeline.png)

- **Why embeddings?** "Absent from exam" and "missed the test" use different words but have similar vectors, so the search still works.
- **Why the same embedding model?** The question and chunks can be compared only if they are in the same vector space.
- Similarity is usually measured with **cosine similarity**: $\text{sim}(q,d) = \dfrac{q \cdot d}{\lVert q\rVert \times \lVert d\rVert}$

---

## c) Suppose the university uses Fixed-size Chunking with Chunk Size = 500 characters, Chunk Overlap = 50 characters and Document Length = 2,000 characters. Calculate the approximate number of chunks generated, assuming the first chunk starts at the beginning of the document and the final chunk covers the remaining text.

### Ans

**Step size** (distance between the starts of two chunks):

$$\text{Step} = \text{Chunk size} - \text{Overlap} = 500 - 50 = 450$$

**Number of chunks:**

$$N = \left\lceil \frac{2000 - 50}{450} \right\rceil = \lceil 4.33 \rceil = \mathbf{5}$$

| Chunk | Start | End |
|---|---|---|
| 1 | 0 | 500 |
| 2 | 450 | 950 |
| 3 | 900 | 1400 |
| 4 | 1350 | 1850 |
| 5 | 1800 | 2000 (remaining text) |

So approximately **5 chunks** are generated.

### Explanation / exam prep

- **Always round up.** 4.33 means 4 chunks are not enough, so a 5th is needed for the remaining text.
- **Common mistake:** 2000 ÷ 500 = 4. This is wrong because it ignores the overlap.
- **Why overlap?** So that a sentence cut at the end of one chunk still appears in the next one.
- If you forget the formula, just write the table: add 450 to each start until the end reaches 2000.

![Chunking diagram](../images/q10_chunking.png)
