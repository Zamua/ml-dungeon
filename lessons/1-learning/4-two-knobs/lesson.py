"""Learn the slope and the intercept together.

Run from the project folder: uv run python lessons/1-learning/4-two-knobs/lesson.py
"""

sizes = [10, 15, 20, 25, 30]  # hundreds of square feet
prices = [200, 270, 370, 430, 530]  # thousands of dollars


def predict(sizes, slope, intercept):
    return [slope * size + intercept for size in sizes]


def score(predictions, actuals):
    errors = [p - a for p, a in zip(predictions, actuals)]
    return sum(e**2 for e in errors) / len(errors)


def loss_at(slope, intercept):
    return score(predict(sizes, slope, intercept), prices)


# Measure both changes from the same position, then update both knobs.
# A function can return two values: return slope, intercept
def descend(slope, intercept, rate, steps):
    for i in range(steps):
        change_slope = ...
        change_intercept = ...
        slope = ...
        intercept = ...
    return slope, intercept


for steps in [100, 1000, 10000, 100000]:
    slope, intercept = descend(0, 0, 0.1, steps)
    if slope is ...:
        print("Fill in descend first.")
        break
    loss = loss_at(slope, intercept)
    print(f"{steps} steps: slope {slope:.2f}, intercept {intercept:.2f}, loss {loss:.2f}")
