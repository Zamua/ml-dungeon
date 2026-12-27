"""Work out the steepness exactly instead of measuring it with a nudge.

Run from the project folder: uv run python lessons/1-learning/5-exact-steepness/lesson.py
"""

sizes = [1, 1.5, 2, 2.5, 3]  # thousands of square feet
prices = [200, 270, 370, 430, 530]  # thousands of dollars


def predict(sizes, slope, intercept):
    return [slope * size + intercept for size in sizes]


def score(predictions, actuals):
    errors = [p - a for p, a in zip(predictions, actuals)]
    return sum(e**2 for e in errors) / len(errors)


def loss_at(slope, intercept):
    return score(predict(sizes, slope, intercept), prices)


# The approach from lesson 1.4, divided by the nudge to give loss change per unit.
def measured_steepness(slope, intercept):
    nudge = 0.01
    here = loss_at(slope, intercept)
    return (
        (loss_at(slope + nudge, intercept) - here) / nudge,
        (loss_at(slope, intercept + nudge) - here) / nudge,
    )


# Return the same two numbers using calculus, with no nudge and no loss_at.
def exact_steepness(slope, intercept):
    predictions = predict(sizes, slope, intercept)
    return sum([2*(prediction - actual) * size for size, prediction, actual in zip(sizes, predictions, prices)]) / len(sizes), sum([2*(prediction - actual) for _, prediction, actual in zip(sizes, predictions, prices)]) / len(sizes)

def descend():
    slope = 0
    intercept = 0
    steps = 1000
    rate = 0.1
    for step in range(steps):
        steep_slope, steep_intercept = exact_steepness(slope, intercept)
        slope -= rate*steep_slope
        intercept -= rate*steep_intercept

        if step == 99:
            print(f"step {step+1}  slope {slope}, intercept {intercept}")
        if step == 999:
            print(f"step {step+1} slope {slope}, intercept {intercept}")
descend()

# for slope, intercept in [(0, 0), (100, 50), (164, 32)]:
#     print(f"slope {slope}, intercept {intercept}")
#     print("  measured:", measured_steepness(slope, intercept))
#     print("  exact:   ", exact_steepness(slope, intercept))

