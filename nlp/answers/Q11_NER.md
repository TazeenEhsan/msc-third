# Question 11 — Named Entity Recognition (NER) for Hospital Records

**Sentence:** "The patient was referred by Dr. Rahman to Green Valley Hospital in Dhaka on 12 March 2026."

---

## a) NER and how it helps extract information

**Named Entity Recognition (NER)** is an NLP **sequence-labelling** task. It **locates** spans of text that name real-world things and **classifies** them into predefined categories. It is a core step of **information extraction**: it turns free text into structured data.

**How it helps with unstructured medical documents:**
- Patient records and reports are **free-form text**. Information such as doctors, hospitals, places and dates is buried in sentences and cannot be queried directly.
- NER **automatically tags** these items, so each sentence becomes a structured record:

| Field | Extracted value |
|---|---|
| Referring doctor (PERSON) | Dr. Rahman |
| Hospital (ORGANIZATION) | Green Valley Hospital |
| Location (LOCATION) | Dhaka |
| Date (DATE) | 12 March 2026 |

- These records can be stored in a database, searched ("all referrals to Green Valley Hospital in March"), linked to patient histories, and used for analytics, all without manual reading. This saves time and reduces human error.

**Four entity categories:**
1. **PERSON (PER):** names of people, e.g. *Dr. Rahman*
2. **ORGANIZATION (ORG):** hospitals, companies, institutions, e.g. *Green Valley Hospital*
3. **LOCATION (LOC / GPE):** cities, countries, addresses, e.g. *Dhaka*
4. **DATE / TIME:** e.g. *12 March 2026*

*(Domain-specific medical NER can also use DISEASE, DRUG, DOSAGE, SYMPTOM and TEST.)*

---

## b) BIO tagging

**Scheme:** **B-X** = first token of entity X, **I-X** = a following token inside the same entity, **O** = outside any entity.

| # | Word | BIO tag |
|---|---|---|
| 1 | The | O |
| 2 | patient | O |
| 3 | was | O |
| 4 | referred | O |
| 5 | by | O |
| 6 | Dr. | **B-PER** |
| 7 | Rahman | **I-PER** |
| 8 | to | O |
| 9 | Green | **B-ORG** |
| 10 | Valley | **I-ORG** |
| 11 | Hospital | **I-ORG** |
| 12 | in | O |
| 13 | Dhaka | **B-LOC** |
| 14 | on | O |
| 15 | 12 | **B-DATE** |
| 16 | March | **I-DATE** |
| 17 | 2026 | **I-DATE** |
| 18 | . | O |

**Entities found:**
- **PERSON:** Dr. Rahman
- **ORGANIZATION:** Green Valley Hospital
- **LOCATION:** Dhaka
- **DATE:** 12 March 2026

> Note: some annotation guidelines treat a title as outside the name, giving "Dr." = **O** and "Rahman" = **B-PER**. Both are accepted. Use whichever your course follows.

**Why BIO is needed:** it marks entity **boundaries**, so a multi-word entity such as "Green Valley Hospital" is recognised as **one** organisation and not three separate words.

---

## c) NER vs POS tagging, and why NER suits a hospital system

| Aspect | POS tagging | NER |
|---|---|---|
| **Question answered** | What is the **grammatical role** of each word? | Is this word or phrase a **real-world named thing**, and what type? |
| **Labels** | Noun, Verb, Adjective, Preposition… (NN, VB, JJ, IN) | PERSON, ORG, LOCATION, DATE… |
| **Coverage** | **Every** token gets a tag | Only entity spans are tagged; the rest are **O** |
| **Unit** | Single words | Can span **multiple words** (BIO) |
| **Level** | Syntactic (grammar) | Semantic (meaning) |
| **Example: "Dhaka"** | NNP (proper noun) | LOCATION |
| **Example: "Green Valley Hospital"** | JJ, NNP, NNP (3 separate tags) | One ORGANIZATION entity |

POS tells you "Dhaka" is a *proper noun*, but **not that it is a city**. NER gives that semantic category. POS is often used as a **feature** that helps NER.

**Why NER is useful for an automated hospital information-extraction system:**
1. **Automation at scale:** it extracts doctors, hospitals, locations and dates from thousands of reports with no manual reading.
2. **Structured data:** it fills database fields and electronic health records, enabling search, filtering and reporting.
3. **Clinical tracking:** it links patients to referring doctors, hospitals and dates, supporting referral tracking and the patient timeline.
4. **Downstream tasks:** it feeds relation extraction (doctor *referred* patient *to* hospital), question answering and analytics.
5. **Privacy:** it can find PERSON, LOCATION and DATE entities to **anonymise patient data** for research.
