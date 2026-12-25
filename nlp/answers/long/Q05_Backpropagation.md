# Question 5 — Backpropagation and Gradient Descent

## Question

A company develops a neural network to classify customer feedback. During training, the model makes incorrect predictions. The data scientist wants to reduce the prediction error by updating the network weights.

Consider a simple neuron:

- Input $x = 2$
- Initial weight $w = 0.5$
- Target output $y = 3$
- Learning rate $lr = 0.1$

The predicted output is $a = wx$. The Loss Function is $L = (a - y)^2$.

---

## a) Explain Backpropagation and describe its major steps, including Loss Calculation, Output Gradient, Hidden Gradient, Weight Gradient and Gradient Descent.

**Answer:**

**Backpropagation** is the algorithm that computes how much **each weight contributed to the error**. It does this by applying the **chain rule** backward from the loss to every weight. **Gradient descent** then uses those gradients to update the weights so the loss decreases.

| Step | What happens | Formula (typical) |
|---|---|---|
| **0. Forward pass** | Compute the prediction from the current weights | $\hat y = f(Wx + b)$ |
| **1. Loss calculation** | Measure the error between the prediction and the target | MSE $L = (\hat y - y)^2$ or cross-entropy |
| **2. Output gradient** | Gradient of the loss w.r.t. the output layer (the error signal at the output) | $\delta^{out} = \dfrac{\partial L}{\partial z^{out}}$ (e.g. $\hat y - y$ for softmax + CE) |
| **3. Hidden gradient** | Pass the error back to the hidden layers with the chain rule | $\delta^{h} = (W^{out})^{\top}\delta^{out} \odot f'(z^{h})$ |
| **4. Weight gradient** | Gradient for each weight = its incoming activation × the error at its destination | $\dfrac{\partial L}{\partial W} = \delta \cdot a_{prev}^{\top}$ |
| **5. Gradient descent** | Move each weight a small step **against** its gradient | $w \leftarrow w - lr \cdot \dfrac{\partial L}{\partial w}$ |

Repeat steps 0–5 over many examples and epochs until the loss is minimised.

---

## b) Calculate the initial prediction and Loss. Then calculate the gradient $\dfrac{\partial L}{\partial w} = \dfrac{\partial L}{\partial a} \times \dfrac{\partial a}{\partial w}$.

**Answer:**

**Prediction:**

$$a = wx = 0.5 \times 2 = \boxed{1}$$

**Loss:**

$$L = (a - y)^2 = (1 - 3)^2 = (-2)^2 = \boxed{4}$$

**Gradient (chain rule):**

$$\frac{\partial L}{\partial a} = 2(a - y) = 2(1 - 3) = -4$$

$$\frac{\partial a}{\partial w} = x = 2$$

$$\frac{\partial L}{\partial w} = \frac{\partial L}{\partial a} \times \frac{\partial a}{\partial w} = (-4)(2) = \boxed{-8}$$

The **negative** gradient means that **increasing $w$ decreases the loss**.

---

## c) Update the weight using $w_{new} = w_{old} - lr \times gradient$. Calculate the new Loss after updating the weight. Explain how Gradient Descent helps a neural network learn from incorrect predictions.

**Answer:**

$$w_{new} = w_{old} - lr \times \text{gradient} = 0.5 - 0.1 \times (-8) = 0.5 + 0.8 = \boxed{1.3}$$

**New prediction and loss:**

$$a_{new} = 1.3 \times 2 = 2.6, \qquad L_{new} = (2.6 - 3)^2 = (-0.4)^2 = \boxed{0.16}$$

| | $w$ | $a$ | Loss |
|---|---|---|---|
| Before | 0.5 | 1.0 | **4.00** |
| After 1 step | 1.3 | 2.6 | **0.16** (96% reduction) |

![Gradient descent on loss curve](../images/q5_gradient_descent.png)

*(The optimum is $w = 1.5$, where $a = 3 = y$ and $L = 0$. Further steps would move $w$ toward 1.5.)*

### How gradient descent helps the network learn from incorrect predictions
- The **loss** measures how wrong the prediction is (here the prediction was 1, the target 3).
- The **gradient** gives the **direction** and **size** of the change that would increase the loss. Moving the **opposite way** reduces it.
- The **learning rate** controls the step size. Too large overshoots the minimum; too small learns slowly.
- Repeating this for every training example pushes the weights toward values where predictions match targets. In other words, the network **learns from its mistakes**: bigger errors give bigger gradients and therefore bigger corrections.
