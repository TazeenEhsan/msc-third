# Q1: Artificial Neural Network (ANN)

> **Draw in the exam?** **Strongly recommended** for (a): ANN layers. Skip for (b) and (c).

**Scenario:** A movie-review platform wants to classify customer reviews as Positive or Negative using an Artificial Neural Network. The system converts text into numerical features before making predictions.

Input: **"The movie was good but the acting was bad."**

Features: Good = 1, Bad = 1, Not = 0. The network has an Input Layer, a Hidden Layer and an Output Layer.

---

## a) Explain the architecture of an Artificial Neural Network (ANN). Describe the roles of Input Layer, Hidden Layer and Output Layer in text classification.

### Ans

An **Artificial Neural Network (ANN)** is a set of connected neurons arranged in layers. Each neuron multiplies its inputs by weights, adds a bias, and applies an activation function:

$$a = f\Big(\sum_i w_i x_i + b\Big)$$

An ANN has three types of layers:

1. **Input layer:** receives the numerical features of the text. It does no calculation. Here it has 3 neurons: Good = 1, Bad = 1, Not = 0.
2. **Hidden layer:** finds patterns by combining the features using weights and an activation function such as ReLU. For example, it can learn that "good" and "bad" together mean a mixed review.
3. **Output layer:** gives the final probabilities, P(Positive) and P(Negative), using Softmax or Sigmoid. The class with the highest probability is the prediction.

**Flow:** Text → Features → Input layer → Hidden layer → Output layer → Positive / Negative

**Diagram:**

```
 INPUT          HIDDEN         OUTPUT
                 (h1)
(Good=1) ───▶    (h2)   ───▶  (Positive)
(Bad=1)  ───▶    (h3)   ───▶  (Negative)
(Not=0)  ───▶    (h4)
              ReLU            Softmax

Every neuron connects to every neuron in the next layer.
```

### Explanation / exam prep

![ANN architecture](../images/q1_ann_architecture.png)

- **Easy way to think about it:** input layer = eyes (receives), hidden layer = brain (thinks), output layer = mouth (gives the answer).
- **Weight** = how important an input is. **Bias** = an extra number that shifts the result.
- The number of hidden neurons is a design choice. The 4 in the picture is only an example.

---

## b) A neuron receives the inputs $x_1 = 1,\ x_2 = 2$; weights $w_1 = 0.5,\ w_2 = -1$; bias $b = 0.5$. Calculate the weighted sum using $z = w_1x_1 + w_2x_2 + b$. Then calculate the output using the ReLU activation function $\text{ReLU}(z) = \max(0, z)$.

### Ans

**Weighted sum:**

$$z = w_1x_1 + w_2x_2 + b$$
$$z = (0.5)(1) + (-1)(2) + 0.5$$
$$z = 0.5 - 2 + 0.5 = \mathbf{-1}$$

**ReLU output:**

$$\text{ReLU}(-1) = \max(0, -1) = \mathbf{0}$$

The output is 0, so this neuron is **inactive** for this input.

### Explanation / exam prep

- ReLU rule: **negative becomes 0, positive stays the same.** So ReLU(−1) = 0, but ReLU(3) = 3.
- No diagram is needed. Write the formula, put in the numbers, then give the answer.
- **Common mistake:** losing the minus sign in $(-1)(2) = -2$.

![Neuron calculation and ReLU](../images/q1_neuron_relu.png)

---

## c) Explain why an Activation Function is required in a Neural Network. Differentiate between ReLU, Sigmoid and Softmax with their applications in NLP classification.

### Ans

An activation function adds **non-linearity** to the network. Without it, many layers together behave like only **one linear layer**, so the network cannot learn complex patterns such as "not good". Activation functions can also turn outputs into probabilities.

| Point | ReLU | Sigmoid | Softmax |
|---|---|---|---|
| Formula | $\max(0, z)$ | $\dfrac{1}{1+e^{-z}}$ | $\dfrac{e^{z_i}}{\sum_j e^{z_j}}$ |
| Output range | 0 to ∞ | 0 to 1 | 0 to 1, total = 1 |
| Used in | Hidden layers | Output layer, binary | Output layer, multi-class |
| Problem | Neuron can "die" (always 0) | Vanishing gradient | Classes must be mutually exclusive |
| NLP use | Hidden layers of a text classifier | Spam / Not spam | Positive / Negative / Neutral |

### Explanation / exam prep

- **Why layers collapse without activation:** $W_2(W_1x + b_1) + b_2$ is still just $W'x + b'$, which is a straight line.
- **Memory trick:** **R**eLU = hidden, **S**igmoid = **s**ingle yes/no answer, Soft**max** = pick the **max** from many classes.
- For "differentiate" questions, a **table** is better than a diagram.

![Activation functions](../images/q1_activations.png)
