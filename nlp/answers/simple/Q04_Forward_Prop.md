# Q4: Forward Propagation

> **Draw in the exam?** **Skip.** Show your calculation steps clearly instead.

**Scenario:** An e-commerce company develops a two-layer neural network to classify product reviews as Positive or Negative. The network receives two numerical features and generates two output probabilities.

Input vector: $x = [1, 2]$

First layer: $W_1 = \begin{bmatrix}0.5 & -1 \cr 1 & 0.5\end{bmatrix},\ b_1 = [0,\ 0.5]$

Second layer: $W_2 = \begin{bmatrix}0.2 & -0.4 \cr 0.1 & 0.3\end{bmatrix},\ b_2 = [0,\ 0]$

---

## a) Explain Forward Propagation and describe how input features pass through the hidden and output layers to generate a prediction.

### Ans

**Forward propagation** is the process of passing the input through the network, **layer by layer, from input to output**, to get a prediction. The weights do not change during this process.

**Steps:**
1. **Input layer:** receives the features, $x = [1, 2]$.
2. **Hidden layer:** calculates the weighted sum $z_1 = W_1x + b_1$, then applies ReLU: $a_1 = \text{ReLU}(z_1)$.
3. **Output layer:** calculates one score for each class: $z_2 = W_2a_1 + b_2$.
4. **Softmax:** changes the scores into probabilities.
5. **Prediction:** the class with the highest probability is selected.

$$x \rightarrow z_1 \rightarrow \text{ReLU} \rightarrow a_1 \rightarrow z_2 \rightarrow \text{Softmax} \rightarrow \text{Class}$$

### Explanation / exam prep

- Each layer does just two things: **(1) multiply and add, (2) activate.**
- The arrow line in the answer already works as a diagram, so you do not need to draw anything.
- **Forward** = make the prediction. **Backward** = correct the weights (Q5).

![Forward propagation with values](../images/q4_forward_prop.png)

---

## b) Calculate the hidden-layer output using $z_1 = W_1x + b_1$. Apply ReLU and determine the final hidden-layer activation vector.

### Ans

**Neuron 1:** $(0.5)(1) + (-1)(2) + 0 = 0.5 - 2 = \mathbf{-1.5}$

**Neuron 2:** $(1)(1) + (0.5)(2) + 0.5 = 1 + 1 + 0.5 = \mathbf{2.5}$

$$z_1 = [-1.5,\ 2.5]$$

**Apply ReLU:**

$$a_1 = [\max(0, -1.5),\ \max(0, 2.5)] = \mathbf{[0,\ 2.5]}$$

The first neuron is inactive and the second neuron passes 2.5.

### Explanation / exam prep

- **How to multiply:** each **row** of $W_1$ belongs to one neuron. Multiply the row by $x$, add up, then add that neuron's bias.
- **Common mistakes:** forgetting the bias 0.5 for neuron 2, or using columns instead of rows.

---

## c) Calculate the output-layer values using $z_2 = W_2a_1 + b_2$. The Softmax output is given as $P = [0.148,\ 0.852]$. Determine the predicted class and explain how Softmax converts output scores into probabilities.

### Ans

**Output 1:** $(0.2)(0) + (-0.4)(2.5) + 0 = \mathbf{-1.0}$

**Output 2:** $(0.1)(0) + (0.3)(2.5) + 0 = \mathbf{0.75}$

$$z_2 = [-1.0,\ 0.75]$$

**Predicted class:** $P = [0.148,\ 0.852]$. Since 0.852 is the highest, the prediction is **Class 2**. If the class order is [Positive, Negative], the review is **Negative** with 85.2% probability.

**How Softmax works:**

$$P_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

1. Take the exponential ($e^z$) of each score, so every value becomes positive.
2. Divide each value by the total.
3. Every result is now between 0 and 1, and the total is 1.
4. The highest score always gets the highest probability.

### Explanation / exam prep

**Checking the given probabilities** (worth writing if you have time):

$$e^{-1.0} = 0.368, \quad e^{0.75} = 2.117, \quad \text{total} = 2.485$$
$$P_1 = \frac{0.368}{2.485} = 0.148 \qquad P_2 = \frac{2.117}{2.485} = 0.852$$

- Use $a_1 = [0, 2.5]$ here, **not** $z_1$. This is a common mistake.
- The question does not number the classes, so write your assumption: "assuming the order is [Positive, Negative]".
