# Q5: Backpropagation and Gradient Descent

> **Draw in the exam?** **Skip.** Show your calculation steps clearly instead.

**Scenario:** A company develops a neural network to classify customer feedback. During training, the model makes incorrect predictions. The data scientist wants to reduce the prediction error by updating the network weights.

A simple neuron has: Input $x = 2$, Initial weight $w = 0.5$, Target output $y = 3$, Learning rate $lr = 0.1$.

Predicted output: $a = wx$. Loss function: $L = (a - y)^2$.

---

## a) Explain Backpropagation and describe its major steps, including Loss Calculation, Output Gradient, Hidden Gradient, Weight Gradient and Gradient Descent.

### Ans

**Backpropagation** is a training method that sends the error **backward** from the output to the earlier layers. It uses the **chain rule** to find how much each weight caused the error. The weights are then updated to reduce the error.

**Major steps** (after a forward pass makes a prediction):

1. **Loss calculation:** measure the difference between the prediction and the target, e.g. $L = (a - y)^2$.
2. **Output gradient:** find how the loss changes with the output layer's value.
3. **Hidden gradient:** pass the error back to the hidden layers using the chain rule.
4. **Weight gradient:** find how much each weight affected the loss, $\dfrac{\partial L}{\partial w}$.
5. **Gradient descent:** update each weight in the opposite direction of its gradient:

$$w_{new} = w_{old} - lr \times \frac{\partial L}{\partial w}$$

These steps are repeated many times until the loss becomes small.

### Explanation / exam prep

**Flow to remember** (no need to draw it):

```
FORWARD  ▶   Input ──▶ Hidden ──▶ Output ──▶ Loss
BACKWARD ◀   update w ◀── hidden grad ◀── output grad ◀── Loss
```

- **Easy way to think about it:** you get a wrong exam answer, trace back which step caused it, and correct that step.
- **Gradient** = the direction in which the loss *increases*. We want it to decrease, so we go the **opposite** way (the minus sign).
- Remember the order: **Loss → Output → Hidden → Weight → Update.**

---

## b) Calculate the initial prediction and Loss. Then calculate the gradient $\dfrac{\partial L}{\partial w} = \dfrac{\partial L}{\partial a} \times \dfrac{\partial a}{\partial w}$.

### Ans

**Prediction:**

$$a = wx = 0.5 \times 2 = \mathbf{1}$$

**Loss:**

$$L = (a - y)^2 = (1 - 3)^2 = \mathbf{4}$$

**Gradient:**

$$\frac{\partial L}{\partial a} = 2(a - y) = 2(1 - 3) = -4$$
$$\frac{\partial a}{\partial w} = x = 2$$
$$\frac{\partial L}{\partial w} = (-4) \times 2 = \mathbf{-8}$$

The gradient is negative, so **increasing the weight will reduce the loss**.

### Explanation / exam prep

- $\frac{\partial L}{\partial a} = 2(a-y)$ comes from differentiating $(a-y)^2$, the same rule as $x^2 \rightarrow 2x$.
- $\frac{\partial a}{\partial w} = x$ because $a = wx$.
- **Common mistake:** writing +8. Keep the sign, because it decides the direction of the update.

---

## c) Update the weight using $w_{new} = w_{old} - lr \times gradient$. Calculate the new Loss after updating the weight. Explain how Gradient Descent helps a neural network learn from incorrect predictions.

### Ans

**New weight:**

$$w_{new} = 0.5 - 0.1 \times (-8) = 0.5 + 0.8 = \mathbf{1.3}$$

**New prediction:**

$$a = 1.3 \times 2 = 2.6$$

**New loss:**

$$L = (2.6 - 3)^2 = (-0.4)^2 = \mathbf{0.16}$$

The loss fell from **4 to 0.16**, so the model has improved.

**How gradient descent helps the network learn:**
- The loss shows how wrong the prediction is.
- The gradient shows which direction to change the weight.
- The learning rate controls how big the change is.
- A bigger mistake gives a bigger gradient, so the correction is also bigger.
- Repeating this process moves the predictions closer to the targets.

### Explanation / exam prep

- **Easy way to think about it:** walking down a hill in fog. Feel the slope, take a small step down, and repeat until you reach the bottom.
- The perfect weight here is $w = 1.5$, because $1.5 \times 2 = 3$. After one step we are already at 1.3.
- Learning rate **too large** = jumps over the minimum. **Too small** = learns very slowly.
- **Common mistake:** minus times minus is **plus**, so $0.5 - (-0.8) = 1.3$.

![Gradient descent on loss curve](../images/q5_gradient_descent.png)
