# Q11 — NER (Short)

## Question

A hospital wants to develop an NLP-based information extraction system to automatically identify important information from patient records, medical reports and hospital documents. The system uses Named Entity Recognition (NER) to identify entities such as Person Names, Organization Names, Locations and Dates.

Consider the following sentence extracted from a hospital report:

**"The patient was referred by Dr. Rahman to Green Valley Hospital in Dhaka on 12 March 2026."**

---

## a) Explain Named Entity Recognition (NER) and describe how it helps automatically extract meaningful information from unstructured medical documents. Identify four possible entity categories used in NER.

**Answer:**

NER **finds and classifies named entities** in text. It turns unstructured reports into structured fields (doctor, hospital, place, date) that can be stored and searched automatically.
**Categories:** PERSON, ORGANIZATION, LOCATION, DATE.

## b) Identify and classify the named entities in the given sentence using the BIO tagging scheme (B-Beginning, I-Inside and O-Outside). Present your answer in a table showing each word and its corresponding BIO tag.

**Answer:**

| Word | Tag | Word | Tag |
|---|---|---|---|
| The | O | Valley | I-ORG |
| patient | O | Hospital | I-ORG |
| was | O | in | O |
| referred | O | Dhaka | B-LOC |
| by | O | on | O |
| Dr. | B-PER | 12 | B-DATE |
| Rahman | I-PER | March | I-DATE |
| to | O | 2026 | I-DATE |
| Green | B-ORG | . | O |

## c) Explain the difference between Named Entity Recognition and Part-of-Speech (POS) Tagging. Why is NER useful for developing an automated hospital information extraction system?

**Answer:**

| POS | NER |
|---|---|
| Grammatical role (noun, verb…) | Real-world type (person, org…) |
| Tags every word | Tags entity spans; the rest are O |
| "Dhaka" = proper noun | "Dhaka" = LOCATION |

**Useful for a hospital system:** it automatically extracts doctors, hospitals and dates into a database, which supports referral tracking, search, analytics and anonymising patient data.
