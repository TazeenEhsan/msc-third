# Question 4 — Forward Propagation in a Two-Layer Network

## Question

An e-commerce company develops a two-layer neural network to classify product reviews as Positive or Negative. The network receives two numerical features and generates two output probabilities.

The input vector is $x = [1, 2]$.

The first layer has two neurons with:
$$W_1 = \begin{bmatrix}0.5 & -1 \cr 1 & 0.5\end{bmatrix}, \qquad b_1 = [0,\ 0.5]$$

The second layer has:
$$W_2 = \begin{bmatrix}0.2 & -0.4 \cr 0.1 & 0.3\end{bmatrix}, \qquad b_2 = [0,\ 0]$$

---

## a) Explain Forward Propagation and describe how input features pass through the hidden and output layers to generate a prediction.

**Answer:**

**Forward propagation** is the process of passing the input **forward, layer by layer**, from the input layer to the output layer to produce a prediction. No weights change during this pass.

At each layer:
1. **Linear step:** $z^{[l]} = W^{[l]}a^{[l-1]} + b^{[l]}$ (weighted sum + bias)
2. **Activation step:** $a^{[l]} = f(z^{[l]})$ (ReLU in the hidden layer, Softmax at the output)

For this network:

$$x \xrightarrow{\ W_1x + b_1\ } z_1 \xrightarrow{\text{ReLU}} a_1 \xrightarrow{\ W_2a_1 + b_2\ } z_2 \xrightarrow{\text{Softmax}} P \xrightarrow{\arg\max} \text{class}$$

- **Input layer:** holds the two numerical review features.
- **Hidden layer:** transforms the features into a new representation and adds non-linearity (ReLU).
- **Output layer:** produces one raw score (**logit**) per class. Softmax turns the scores into probabilities, and the largest one is the prediction.

![Forward propagation with values](../images/q4_forward_prop.png)

---

## b) Calculate the hidden-layer output using $z_1 = W_1x + b_1$. Apply ReLU and determine the final hidden-layer activation vector.

**Answer:**

$$z_1 = W_1x + b_1 =
\begin{bmatrix}0.5(1) + (-1)(2) \cr 1(1) + 0.5(2)\end{bmatrix} + \begin{bmatrix}0 \cr 0.5\end{bmatrix}
= \begin{bmatrix}0.5 - 2 + 0 \cr 1 + 1 + 0.5\end{bmatrix}
= \boxed{\begin{bmatrix}-1.5 \cr 2.5\end{bmatrix}}$$

Apply ReLU element-wise:

$$a_1 = \text{ReLU}(z_1) = \begin{bmatrix}\max(0, -1.5) \cr \max(0, 2.5)\end{bmatrix} = \boxed{\begin{bmatrix}0 \cr 2.5\end{bmatrix}}$$

Hidden neuron 1 is **switched off** (negative input), and neuron 2 passes 2.5.

---

## c) Calculate the output-layer values using $z_2 = W_2a_1 + b_2$. The Softmax output is given as $P = [0.148,\ 0.852]$. Determine the predicted class and explain how Softmax converts output scores into probabilities.

**Answer:**

$$z_2 = W_2a_1 + b_2 =
\begin{bmatrix}0.2(0) + (-0.4)(2.5) \cr 0.1(0) + 0.3(2.5)\end{bmatrix} + \begin{bmatrix}0 \cr 0\end{bmatrix}
= \boxed{\begin{bmatrix}-1.0 \cr 0.75\end{bmatrix}}$$

**Softmax (verification):**

$$e^{-1.0} = 0.3679,\quad e^{0.75} = 2.1170,\quad \text{sum} = 2.4849$$

$$P_1 = \frac{0.3679}{2.4849} = 0.148,\qquad P_2 = \frac{2.1170}{2.4849} = 0.852$$

$$P = [0.148,\ 0.852] \ \checkmark$$

**Predicted class = Class 2** (probability 0.852, which is 85.2%).
If the outputs are ordered **[Positive, Negative]** as listed in the question, the review is classified as **Negative**.

### How Softmax converts scores into probabilities

$$\text{Softmax}(z_i) = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

1. **Exponentiate** each score. This makes every value positive and magnifies differences, so higher scores dominate.
2. **Divide by the sum** of all exponentials. This normalises the values so that every probability is between 0 and 1 and they **sum to 1**.
3. The **order is preserved**: the largest logit (0.75) gets the largest probability (0.852).
4. The class with the highest probability is chosen with **argmax**.
