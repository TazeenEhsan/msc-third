# Q4 — Forward Propagation (Short)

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

The input passes forward layer by layer: $z = Wa + b$, then $a = f(z)$.
$$x \to z_1 = W_1x + b_1 \xrightarrow{\text{ReLU}} a_1 \to z_2 = W_2a_1 + b_2 \xrightarrow{\text{Softmax}} P \to \arg\max$$

## b) Calculate the hidden-layer output using $z_1 = W_1x + b_1$. Apply ReLU and determine the final hidden-layer activation vector.

**Answer:**

$$z_1 = \begin{bmatrix}0.5(1) - 1(2) + 0 \cr 1(1) + 0.5(2) + 0.5\end{bmatrix} = \begin{bmatrix}-1.5 \cr 2.5\end{bmatrix} \xrightarrow{\text{ReLU}} a_1 = \boxed{\begin{bmatrix}0 \cr 2.5\end{bmatrix}}$$

## c) Calculate the output-layer values using $z_2 = W_2a_1 + b_2$. The Softmax output is given as $P = [0.148,\ 0.852]$. Determine the predicted class and explain how Softmax converts output scores into probabilities.

**Answer:**

$$z_2 = \begin{bmatrix}0.2(0) - 0.4(2.5) \cr 0.1(0) + 0.3(2.5)\end{bmatrix} = \boxed{\begin{bmatrix}-1.0 \cr 0.75\end{bmatrix}}, \quad P = [0.148, 0.852]$$

**Prediction: Class 2** (85.2%), which is **Negative** if the order is [Positive, Negative].

![Forward](../images/q4_forward_prop.png)

**Softmax** $= \frac{e^{z_i}}{\sum e^{z_j}}$: exponentiate (all values positive), then divide by the sum (values in 0–1, summing to 1). The largest score gets the largest probability.
