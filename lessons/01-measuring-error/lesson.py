"""Two people drew a line to predict house prices. Whose is better?

Write `score` so that one number summarizes how well predictions match reality.
Before running, write down which line you expect to win and by how much.

Run: uv run python lessons/01-measuring-error/lesson.py
"""

sizes = [10, 15, 20, 25, 30]  # hundreds of square feet
prices = [200, 270, 370, 430, 530]  # thousands of dollars


def predict(sizes, slope, intercept):
    return [slope * size + intercept for size in sizes]


def score(predictions, actuals):
    return ...


print("line A:", score(predict(sizes, 16.5, 30), prices))
print("line B:", score(predict(sizes, 0, 360), prices))
