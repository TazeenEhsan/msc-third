# NLP CSE432: Simple Answers

Similar questions are grouped together. Finish one group before you start the next.

## Group A: Neural Network Basics

**Why together:** all three use the same neuron formula, z = wx + b. Q1 uses one neuron, Q4 uses a full network, and Q5 corrects the weights.

| Question | Topic | Key answer | Draw in the exam? |
|---|---|---|---|
| [Q1](Q01_ANN.md) | ANN, activation functions | z = −1, ReLU = 0 | Yes, (a) |
| [Q4](Q04_Forward_Prop.md) | Forward propagation | a₁ = [0, 2.5], z₂ = [−1, 0.75], Class 2 | No, show the steps |
| [Q5](Q05_Backprop.md) | Backpropagation | gradient = −8, w = 1.3, loss 4 → 0.16 | No, show the steps |

## Group B: Sequence Models and Translation

**Why together:** each question continues from the one before. RNN forgets long sentences, LSTM fixes the memory, Seq2Seq uses LSTM to translate, and BLEU scores the translation.

| Question | Topic | Key answer | Draw in the exam? |
|---|---|---|---|
| [Q2](Q02_BoW_RNN.md) | BoW, RNN, vanishing gradient | Both vectors = [2, 1, 1, 1] | Optional |
| [Q3](Q03_LSTM.md) | LSTM | cₜ = 0.64, hₜ = 0.395 | Yes, (a) |
| [Q6](Q06_Seq2Seq.md) | Seq2Seq, attention | rice ↔ bhat, eat ↔ khai | Yes, (a) |
| [Q7](Q07_BLEU.md) | BLEU | BP = 0.670, BLEU-2 = 0.58 | No, show the steps |

## Group C: Transformers and LLMs

**Why together:** the Transformer is the base of an LLM, and RAG gives an LLM extra documents to read.

| Question | Topic | Key answer | Draw in the exam? |
|---|---|---|---|
| [Q8](Q08_Transformer.md) | Transformer, self-attention | he = boy | Yes, (a) |
| [Q9](Q09_LLM.md) | LLMs, prompting | Prompt 2 = role-based | No, use tables |
| [Q10](Q10_RAG.md) | RAG | 5 chunks | Yes, (b) |

## Group D: Putting Labels on Text

**Why together:** both give labels to text. NER labels each word, and Naive Bayes labels the whole message.

| Question | Topic | Key answer | Draw in the exam? |
|---|---|---|---|
| [Q11](Q11_NER.md) | NER, BIO tagging | PER, ORG, LOC, DATE | No, BIO table required |
| [Q12](Q12_Naive_Bayes.md) | Naive Bayes | 0.1344 vs 0.0060, Urgent | No, show the steps |

No NLP question directly asks for a drawing. "Yes" means a quick sketch is recommended because the question asks for an architecture or a complete workflow.

## Practise by question type

Use this to practise one skill at a time, such as only the calculations.

| Type | Parts |
|---|---|
| **Calculate or solve** | [Q1(b)](Q01_ANN.md), [Q3(b)](Q03_LSTM.md), [Q4(b), (c)](Q04_Forward_Prop.md), [Q5(b), (c)](Q05_Backprop.md), [Q7(b)](Q07_BLEU.md), [Q10(c)](Q10_RAG.md), [Q11(b)](Q11_NER.md), [Q12(b)](Q12_Naive_Bayes.md) |
| **Explain the architecture or steps** | [Q1(a)](Q01_ANN.md), [Q3(a)](Q03_LSTM.md), [Q4(a)](Q04_Forward_Prop.md), [Q5(a)](Q05_Backprop.md), [Q6(a), (b)](Q06_Seq2Seq.md), [Q8(a)](Q08_Transformer.md), [Q10(b)](Q10_RAG.md) |
| **Differentiate** | [Q1(c)](Q01_ANN.md), [Q3(c)](Q03_LSTM.md), [Q8(a)](Q08_Transformer.md), [Q9(c)](Q09_LLM.md), [Q10(a)](Q10_RAG.md), [Q11(c)](Q11_NER.md) |
| **Explain a problem or limitation** | [Q2(a), (b)](Q02_BoW_RNN.md), [Q6(c)](Q06_Seq2Seq.md), [Q7(a)](Q07_BLEU.md), [Q12(c)](Q12_Naive_Bayes.md) |
| **Explain a concept** | [Q7(c)](Q07_BLEU.md), [Q8(b)](Q08_Transformer.md), [Q9(a), (b)](Q09_LLM.md), [Q11(a)](Q11_NER.md), [Q12(a)](Q12_Naive_Bayes.md) |

## Answer format

- **Question:** the exact question text
- **Ans:** what to write in the exam, including the sketch when a drawing is strongly recommended
- **Explanation / exam prep:** for your own understanding. It has images, easy examples and common mistakes
