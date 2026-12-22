# Q5 — Backpropagation (Short)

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

1. **Loss:** measure the error, e.g. $L = (a - y)^2$.
2. **Output gradient:** $\partial L / \partial z_{out}$, the error at the output.
3. **Hidden gradient:** pass the error back with the chain rule, $\delta_h = W^\top\delta_{out} \odot f'(z_h)$.
4. **Weight gradient:** $\partial L / \partial W = \delta \cdot a_{prev}$.
5. **Gradient descent:** $w \leftarrow w - lr \cdot \partial L / \partial w$.

## b) Calculate the initial prediction and Loss. Then calculate the gradient $\dfrac{\partial L}{\partial w} = \dfrac{\partial L}{\partial a} \times \dfrac{\partial a}{\partial w}$.

**Answer:**

$$a = 0.5 \times 2 = 1, \qquad L = (1 - 3)^2 = \boxed{4}$$
$$\frac{\partial L}{\partial w} = 2(a - y) \cdot x = 2(-2)(2) = \boxed{-8}$$

## c) Update the weight using $w_{new} = w_{old} - lr \times gradient$. Calculate the new Loss after updating the weight. Explain how Gradient Descent helps a neural network learn from incorrect predictions.

**Answer:**

$$w_{new} = 0.5 - 0.1(-8) = \boxed{1.3}, \quad a = 2.6, \quad L_{new} = (2.6 - 3)^2 = \boxed{0.16}$$
The loss drops from 4 to 0.16.

![GD](../images/q5_gradient_descent.png)

**Gradient descent** moves the weight **opposite to the gradient**, which is downhill on the loss curve. A bigger error gives a bigger correction, and repeating this reduces wrong predictions.
