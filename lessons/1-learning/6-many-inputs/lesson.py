"""Predict prices from several inputs, using NumPy instead of loops.

Fill in one function at a time and rerun; each has a check.
Run from the project folder: uv run python lessons/1-learning/6-many-inputs/lesson.py
"""

import numpy as np

# One row per house, one column per input.
#   size (1,000 sq ft), bedrooms, age (decades)
X = np.array([
    [1.0, 2, 2],
    [1.5, 2, 3],
    [2.0, 3, 1],
    [2.5, 4, 5],
    [3.0, 4, 1],
    [1.2, 3, 6],
    [2.2, 2, 0],
    [2.8, 5, 7],
])
prices = np.array([200, 270, 370, 430, 530, 225, 380, 490])  # thousands of dollars


# 1. Return every house's predicted price as one array.
#    weights has one number per column of X; bias is a single number.
def predict(X, weights, bias):
    return ...


# 2. Return the steepness for all the weights (an array of 3) and for the bias.
def gradient(X, prices, weights, bias):
    return ..., ...


# 3. Start with every knob at 0, take `steps` steps, and return weights, bias.
def train(X, prices, rate, steps):
    return ..., ...


def check(name, got, expected):
    if got is ...:
        print(f"TODO {name}")
        return False
    got, expected = np.asarray(got, dtype=float), np.asarray(expected, dtype=float)
    ok = got.shape == expected.shape and np.allclose(got, expected)
    print(f"{'ok  ' if ok else 'WRONG'} {name}: got {got.round(2)}, expected {expected}")
    return ok


agent = np.array([140, 20, -5])
ready = check("predict", predict(X, agent, 30), [200, 265, 365, 435, 525, 228, 378, 487])
if ready:
    steep_weights, steep_bias = gradient(X, prices, np.zeros(3), 0)
    ready = check("gradient, weights", steep_weights, [-1622, -2443.75, -2260])
    ready = check("gradient, bias", steep_bias, -723.75) and ready
if ready:
    weights, bias = train(X, prices, 0.02, 10000)
    if weights is ...:
        print("TODO train")
    else:
        loss = np.mean((predict(X, weights, bias) - prices) ** 2)
        print(f"weights {weights.round(2)}, bias {bias:.2f}, loss {loss:.2f}")
