# Inverted Pendulum on a Cart (Cart-Pole) Simulation

A real-time simulation of an inverted pendulum mounted on a moving cart, written in Python.
The nonlinear equations of motion are integrated with a 4th-order Runge–Kutta (RK4) method
and visualized with pygame. The pendulum can be balanced manually or by two feedback controllers.

Developed as a Differential Equations course assignment.

<!-- GIF will be added here -->

## Equations of Motion

With cart mass $M$, pendulum mass $m$, rod length $l$, applied force $f$ and angle $\theta$
measured from the upright position:

$$\ddot{x} = \frac{f + m l \sin\theta \, \dot{\theta}^2 - m g \sin\theta \cos\theta}{M + m \sin^2\theta}$$

$$\ddot{\theta} = \frac{g \sin\theta - \ddot{x} \cos\theta}{l}$$

$\ddot{x}$ is computed first and then used to compute $\ddot{\theta}$.

## Control Modes

| Mode | Force | Description |
|---|---|---|
| 0 – Manual | $f = \pm f_0$ | Push the cart left/right with the keyboard |
| 1 – Mode A | $f = a\theta + b\dot{\theta}$ | Keeps the pendulum upright (the cart may drift) |
| 2 – Mode B | $f = a\theta + b\dot{\theta} + c x + d\dot{x}$ | Keeps the pendulum upright **and** brings the cart back to the origin |

**Mode A gains:** Linearizing around $\theta = 0$ gives

$$M l \, \ddot{\theta} + b\dot{\theta} + \big(a - (M+m)g\big)\theta = 0$$

Stability requires $a > (M+m)g \approx 11.77$, so $a = 16$ was chosen.
$b \approx 7.12$ was then found from the critical damping condition ($\Delta = 0$).

**Mode B gains:** $a = 40,\ b = 20,\ c = 0.5,\ d = 2$, tuned in the simulation
(the closed-loop system is 4th order).

## Controls

| Key | Action |
|---|---|
| `A` | Switch mode (Manual → Mode A → Mode B) |
| `L` / `R` | Push the cart left / right (Manual mode) |
| `ESC` | Reset the pendulum to its initial angle (9°) |

## How to Run

```bash
pip install -r requirements.txt
python inverted_pendulum.py
```

## Parameters

| Symbol | Value |
|---|---|
| $M$ (cart mass) | 1.0 kg |
| $m$ (pendulum mass) | 0.2 kg |
| $l$ (rod length) | 3.0 m |
| $f_0$ (manual force) | 7.5 N |
| $h$ (RK4 step) | 0.001 s |