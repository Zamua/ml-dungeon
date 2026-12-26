"""Find a good slope without trying them all.

The intercept stays fixed at 30.
Run from the project folder: uv run python lessons/03-walking-downhill/lesson.py
"""

sizes = [10, 15, 20, 25, 30]  # hundreds of square feet
prices = [200, 270, 370, 430, 530]  # thousands of dollars
intercept = 30


def predict(sizes, slope, intercept):
    return [slope * size + intercept for size in sizes]


def score(predictions, actuals):
    errors = [p - a for p, a in zip(predictions, actuals)]
    return sum(e**2 for e in errors) / len(errors)


def loss_at(slope):
    return score(predict(sizes, slope, intercept), prices)


# Nudge the slope by `step` in whichever direction lowers the loss.
# Stop when neither direction helps, and return the final slope.
#
# Python you may need:
#   while True:   repeats until something stops it
#   if / elif / else
#   return        leaves the function, which also ends the loop
def search(slope, step):
    return ...


for step in [1, 0.5, 0.01]:
    found = search(12, step)
    if found is ...:
        print("Fill in search first.")
        break
    print(f"step {step}: slope {found:.3f}, loss {loss_at(found):.3f}")
