# Question 1 — ANN for Review Sentiment Classification

## Question

A movie-review platform wants to classify customer reviews as Positive or Negative using an Artificial Neural Network. The system converts text into numerical features before making predictions.

Consider the following input: **"The movie was good but the acting was bad."**

The system extracts three features:

| Feature | Value |
|---|---|
| Good | 1 |
| Bad | 1 |
| Not | 0 |

The network has an Input Layer, a Hidden Layer and an Output Layer.

---

## a) Explain the architecture of an Artificial Neural Network (ANN). Describe the roles of Input Layer, Hidden Layer and Output Layer in text classification.

**Answer:**

An **Artificial Neural Network** is a set of connected neurons arranged in layers. Each neuron computes a weighted sum of its inputs plus a bias, then applies an activation function:

$$a = f\Big(\sum_i w_i x_i + b\Big)$$

![ANN architecture](../images/q1_ann_architecture.png)

| Layer | Role in text classification | In this example |
|---|---|---|
| **Input layer** | Receives the numerical features made from the text (BoW, TF-IDF or embeddings). It does no computation and only passes values on. | 3 neurons: `[Good=1, Bad=1, Not=0]` |
| **Hidden layer** | Learns combinations of the features through weights and a non-linear activation (ReLU). It captures patterns such as "good AND bad = mixed" or "not + good = negative". | e.g. 4 ReLU neurons |
| **Output layer** | Turns the hidden representation into class scores or probabilities. It uses **Sigmoid** (1 neuron, binary) or **Softmax** (1 neuron per class). | 2 neurons: P(Positive), P(Negative) |

**Flow:** text → features → input layer → hidden layer (weights + ReLU) → output layer (Softmax) → class with the highest probability. Weights are learned by **backpropagation** (see Q5).

---

## b) A neuron receives the inputs $x_1 = 1,\ x_2 = 2$; weights $w_1 = 0.5,\ w_2 = -1$; bias $b = 0.5$. Calculate the weighted sum using $z = w_1x_1 + w_2x_2 + b$. Then calculate the output using the ReLU activation function $\text{ReLU}(z) = \max(0, z)$.

**Answer:**

**Weighted sum:**

$$z = w_1x_1 + w_2x_2 + b = (0.5)(1) + (-1)(2) + 0.5 = 0.5 - 2 + 0.5 = \boxed{-1}$$

**ReLU output:**

$$\text{ReLU}(z) = \max(0, z) = \max(0, -1) = \boxed{0}$$

![Neuron calculation and ReLU](../images/q1_neuron_relu.png)

**Interpretation:** the weighted sum is negative, so ReLU outputs 0 and this neuron is **inactive** for this input. It passes no signal forward.

---

## c) Explain why an Activation Function is required in a Neural Network. Differentiate between ReLU, Sigmoid and Softmax with their applications in NLP classification.

**Answer:**

**Why they are needed:** without an activation function every layer is linear ($Wx + b$). A stack of linear layers collapses into **one linear layer**:

$$W_2(W_1x + b_1) + b_2 = W'x + b'$$

So a deep network without activations is no better than logistic or linear regression. Activation functions add **non-linearity**, which lets the network learn complex patterns such as negation ("not good"), sarcasm and feature interactions. They also map outputs into useful ranges, such as probabilities.

![Activation functions](../images/q1_activations.png)

| | **ReLU** | **Sigmoid** | **Softmax** |
|---|---|---|---|
| Formula | $\max(0, z)$ | $\dfrac{1}{1+e^{-z}}$ | $\dfrac{e^{z_i}}{\sum_j e^{z_j}}$ |
| Output range | $[0, \infty)$ | $(0, 1)$ | $(0, 1)$, **sum = 1** |
| Where used | **Hidden layers** | **Output for binary / multi-label** | **Output for multi-class** |
| Advantage | Fast; avoids vanishing gradient for $z > 0$ | Output reads as a probability | Gives a probability distribution over classes |
| Weakness | "Dead neurons" (output 0 for $z < 0$) | Saturates, so gradients vanish | Only for mutually exclusive classes |
| NLP example | Hidden layers of a text classifier or Transformer FFN | Spam vs Not-spam; Positive vs Negative (1 output neuron) | Positive / Negative / Neutral; next-word prediction over the vocabulary |
