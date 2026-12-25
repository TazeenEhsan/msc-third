# Q11: Named Entity Recognition (NER)

> **Draw in the exam?** **Skip**, but (b) needs the BIO **table**.

**Scenario:** A hospital wants to develop an NLP-based information extraction system to automatically identify important information from patient records, medical reports and hospital documents. The system uses Named Entity Recognition (NER) to identify entities such as Person Names, Organization Names, Locations and Dates.

Sentence: **"The patient was referred by Dr. Rahman to Green Valley Hospital in Dhaka on 12 March 2026."**

---

## a) Explain Named Entity Recognition (NER) and describe how it helps automatically extract meaningful information from unstructured medical documents. Identify four possible entity categories used in NER.

### Ans

**Named Entity Recognition (NER)** is an NLP task that **finds important names in text** and **classifies them into categories** such as person, organization, location and date.

**How it helps with medical documents:** Medical reports are normally written as free text, so a computer cannot search the information easily. NER finds the important details automatically and changes them into **structured data** that can be saved in a database. This saves time and reduces manual work.

**Four entity categories** (with examples from the sentence):

| Category | Example |
|---|---|
| **Person (PER)** | Dr. Rahman |
| **Organization (ORG)** | Green Valley Hospital |
| **Location (LOC)** | Dhaka |
| **Date (DATE)** | 12 March 2026 |

### Explanation / exam prep

- **Easy way to think about it:** NER is like using a highlighter on a report: one colour for people, another for places, another for dates.
- **Unstructured** = normal sentences. **Structured** = rows and columns, like a table.
- **Extra point:** medical NER can also find diseases, drugs, symptoms and dosages.
- No diagram is needed. The table is enough.

---

## b) Identify and classify the named entities in the given sentence using the BIO tagging scheme (B-Beginning, I-Inside and O-Outside). Present your answer in a table showing each word and its corresponding BIO tag.

### Ans

**B** = first word of an entity, **I** = next word inside the same entity, **O** = not an entity.

| Word | Tag | | Word | Tag |
|---|---|---|---|---|
| The | O | | Valley | **I-ORG** |
| patient | O | | Hospital | **I-ORG** |
| was | O | | in | O |
| referred | O | | Dhaka | **B-LOC** |
| by | O | | on | O |
| Dr. | **B-PER** | | 12 | **B-DATE** |
| Rahman | **I-PER** | | March | **I-DATE** |
| to | O | | 2026 | **I-DATE** |
| Green | **B-ORG** | | . | O |

**Entities found:**
- Person: Dr. Rahman
- Organization: Green Valley Hospital
- Location: Dhaka
- Date: 12 March 2026

### Explanation / exam prep

- The question **asks for a table**, so you must give one. Read the left half first, then the right half. In the exam, one long two-column table is also fine.
- **Rule:** every entity starts with **B**. If it has more words, the rest are **I**. "Dhaka" is one word, so it has only B.
- **Why BIO is useful:** it shows that "Green Valley Hospital" is **one** entity, not three.
- Some books treat the title "Dr." as O and tag "Rahman" as B-PER. Follow your class notes if they do this.

---

## c) Explain the difference between Named Entity Recognition and Part-of-Speech (POS) Tagging. Why is NER useful for developing an automated hospital information extraction system?

### Ans

| Point | POS tagging | NER |
|---|---|---|
| **Purpose** | Finds the **grammar role** of each word | Finds **real-world names** and their type |
| **Labels** | Noun, verb, adjective | Person, organization, location, date |
| **Coverage** | Every word gets a grammar tag | Only entities get a category; other words are O |
| **Unit** | One word | One or more words |
| **Example: "Dhaka"** | Proper noun | Location |

**Why NER is useful for a hospital system:**
1. It extracts doctors, hospitals, places and dates automatically from thousands of reports.
2. It changes free text into structured data for the hospital database.
3. It makes searching easier, for example "all patients referred by Dr. Rahman".
4. It saves time and reduces manual data-entry mistakes.
5. It can find personal details so they can be hidden, which protects patient privacy.

### Explanation / exam prep

- **One-line difference:** POS is about **grammar**, NER is about **meaning**.
- POS says "Dhaka" is a proper noun, but it does not know that it is a **city**. NER does.
- For "differentiate" questions, always use a table and include at least one example row.
