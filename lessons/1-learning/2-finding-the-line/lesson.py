"""Search for a good line instead of being handed one.

The intercept is fixed at 30; only the slope changes.
Run from the project folder: uv run python lessons/1-learning/2-finding-the-line/lesson.py
"""

import matplotlib.pyplot as plt

sizes = [10, 15, 20, 25, 30]  # hundreds of square feet
prices = [200, 270, 370, 430, 530]  # thousands of dollars
intercept = 30


def predict(sizes, slope, intercept):
    return [slope * size + intercept for size in sizes]


# 1. Bring over your mean squared error from lesson 1.1.
def score(predictions, actuals):
    return sum((actual - prediction)**2 for (actual, prediction) in zip(predictions,actuals)) / len(predictions)


slopes = [10 + 0.5 * i for i in range(27)]  # 10.0, 10.5, ..., 23.0

# 2. Build a list with the score of the line at each slope.
losses = [score(predict(sizes, slope, intercept), prices) for slope in slopes]

if losses is ...:
    print("Fill in losses first.")
else:
    # min compares the (loss, slope) pairs by loss first.
    best_loss, best_slope = min(zip(losses, slopes))
    print(f"best slope tried: {best_slope}, loss: {best_loss}")
    plt.plot(slopes, losses, marker="o")
    plt.xlabel("slope")
    plt.ylabel("mean squared error")
    plt.show()
