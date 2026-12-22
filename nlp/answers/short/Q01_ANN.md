# Q1 — ANN (Short)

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

Each neuron computes $a = f(\sum w_ix_i + b)$.
- **Input layer:** receives the text features `[Good=1, Bad=1, Not=0]`; no computation.
- **Hidden layer:** weights + ReLU learn feature combinations (e.g. "good + bad = mixed").
- **Output layer:** Softmax/Sigmoid gives P(Positive), P(Negative), and the largest is the prediction.

![ANN](../images/q1_ann_architecture.png)

## b) A neuron receives the inputs $x_1 = 1,\ x_2 = 2$; weights $w_1 = 0.5,\ w_2 = -1$; bias $b = 0.5$. Calculate the weighted sum using $z = w_1x_1 + w_2x_2 + b$. Then calculate the output using the ReLU activation function $\text{ReLU}(z) = \max(0, z)$.

**Answer:**

$$z = 0.5(1) + (-1)(2) + 0.5 = \boxed{-1}, \qquad \text{ReLU}(-1) = \max(0, -1) = \boxed{0}$$
The neuron is **inactive** (it passes no signal).

## c) Explain why an Activation Function is required in a Neural Network. Differentiate between ReLU, Sigmoid and Softmax with their applications in NLP classification.

**Answer:**

**Why needed:** without them, stacked layers collapse into one linear function. Activations add **non-linearity**, which is what lets the network learn complex patterns (negation, interactions).

| | ReLU | Sigmoid | Softmax |
|---|---|---|---|
| Formula | $\max(0,z)$ | $\frac{1}{1+e^{-z}}$ | $\frac{e^{z_i}}{\sum e^{z_j}}$ |
| Range | $[0,\infty)$ | $(0,1)$ | $(0,1)$, sum = 1 |
| Use in NLP | Hidden layers | Binary output (spam / not spam) | Multi-class output (pos / neg / neutral) |
