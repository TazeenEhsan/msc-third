# Q9: LLMs and Prompting

> **Draw in the exam?** **Skip.** Text and tables are enough.

**Scenario:** A university wants to develop an AI assistant that can answer students' academic questions. The system uses an LLM to understand questions and generate human-like responses.

- **Prompt 1:** "Explain Artificial Intelligence."
- **Prompt 2:** "You are an experienced Computer Science teacher. Explain Artificial Intelligence in simple Bengali with three real-life examples."

---

## a) Explain Large Language Models (LLMs). Describe how an LLM learns language patterns from large amounts of text and generates human-like responses.

### Ans

A **Large Language Model (LLM)** is a very large neural network, usually based on the **Transformer**, that can understand and generate human language. It has billions of parameters and is trained on huge amounts of text such as books and websites. Examples are GPT, Gemini, Claude and LLaMA.

**How it learns:**
1. **Tokenisation:** the text is divided into small units called tokens.
2. **Pre-training:** the model learns to **predict the next token**. For example, for "The capital of Bangladesh is ___" it learns to predict "Dhaka". No manual labels are needed.
3. **Learning patterns:** by repeating this on huge text, it learns grammar, word meanings, facts and writing styles.
4. **Fine-tuning:** it is trained on question-answer examples so that it follows instructions.
5. **Human feedback (RLHF):** people rate the answers, and the model learns to give more helpful and safe ones.

**How it generates responses:** It reads the prompt, predicts the most suitable next token, adds it to the text, and repeats until the answer is complete. Since it learned from human writing, its answers sound human-like.

### Explanation / exam prep

- **Easy way to think about it:** an LLM is like a very powerful version of phone keyboard suggestions.
- **Memory order:** Token → Pre-train → Fine-tune → Feedback.
- No diagram is needed for this part.

---

## b) Explain Autoregressive Decoding. Using the sentence "The capital of Bangladesh is Dhaka", describe how an LLM generates text by predicting one Token at a time.

### Ans

**Autoregressive decoding** means the model generates text **one token at a time**, and each new token depends on **all the previous tokens**. The generated token is added to the input, and the model then predicts the next one.

| Step | Input so far | Next token |
|---|---|---|
| 1 | `<start>` | The |
| 2 | The | capital |
| 3 | The capital | of |
| 4 | The capital of | Bangladesh |
| 5 | The capital of Bangladesh | is |
| 6 | The capital of Bangladesh is | **Dhaka** |
| 7 | The capital of Bangladesh is Dhaka | `<eos>` (stop) |

At step 6, the model gives a probability to every possible token. "Dhaka" has the highest probability, so it is selected. Generation stops at the `<eos>` token.

### Explanation / exam prep

- **Auto** = itself, **regressive** = using previous values. The model uses its **own output as the next input**.
- The formula, if you want extra detail:

$$P(w_1, \dots, w_n) = \prod_{t=1}^{n} P(w_t \mid w_1, \dots, w_{t-1})$$

- **Ways to choose the next token:** greedy (always the highest probability) or sampling (some randomness, controlled by *temperature*).
- The **table is the best way** to show this. A diagram is not necessary.

![Autoregressive decoding](../images/q9_autoregressive.png)

---

## c) Differentiate between Zero-shot, One-shot, Few-shot, Role-based and Step-by-step Prompting. Identify which prompting technique is demonstrated in the second prompt and justify your answer.

### Ans

| Technique | Meaning | Example |
|---|---|---|
| **Zero-shot** | Only the instruction, no example | "Classify this review: *The food was cold.*" |
| **One-shot** | Instruction + 1 solved example | "*Great movie* → Positive. Now: *Boring plot* → ?" |
| **Few-shot** | Instruction + several solved examples | 3 labelled reviews, then a new review |
| **Role-based** | Gives the AI a role | "You are an experienced doctor. Explain…" |
| **Step-by-step** | Asks the AI to reason in steps | "Solve this step by step." |

**The second prompt uses Role-based Prompting.**

**Justification:**
- "**You are an experienced Computer Science teacher**" gives the AI a clear role.
- The role makes the answer clear and simple, like a teacher's explanation.
- "Simple Bengali" and "three real-life examples" are extra instructions about the language and format.
- It is **not few-shot**, because the prompt asks the AI to **produce** examples. It does not **give** any solved examples.

### Explanation / exam prep

- **The trap:** "three real-life examples" looks like few-shot, but it is not. Few-shot means the examples are **inside the prompt**. Mentioning this shows you understand the topic.
- **"Shot" = a solved example.** Zero = 0, one = 1, few = about 2 to 5.
- **Quick clue:** "You are a..." = role-based. "Step by step" = step-by-step, also called chain-of-thought.
- Prompt 1 is **zero-shot**: only an instruction, with no role and no example.
