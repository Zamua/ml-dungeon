"""Find a good slope without trying them all.

The intercept stays fixed at 30.
Run from the project folder: uv run python lessons/1-learning/3-walking-downhill/lesson.py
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
    best_slope = slope
    while True:
        if best_slope <= slope and loss_at(best_slope - step) <= loss_at(best_slope):
            best_slope -= step
        elif best_slope >= slope and loss_at(best_slope + step) <= loss_at(best_slope):
            best_slope += step
        else:
            return best_slope

for step in [1, 0.5, 0.01]:
    found = search(12, step)
    if found is ...:
        print("Fill in search first.")
        break
    print(f"step {step}: slope {found:.3f}, loss {loss_at(found):.3f}")

def descend(slope, rate, steps):
    best_slope = slope
    for i in range(steps):
        print(best_slope)
        change_loss = loss_at(best_slope+.01) - loss_at(best_slope)
        best_slope -= rate * change_loss
    return best_slope

for rate in [0.01, 0.1, 0.2, 0.25]:
    found = descend(12, rate, 100)
    print(f"rate {rate}: slope {found:.3f}, loss {loss_at(found):.3f}")

