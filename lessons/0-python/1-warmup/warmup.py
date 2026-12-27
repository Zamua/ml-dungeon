"""Just enough Python for lesson 1.1.

Read each example, then replace each `...` with your code.
Run: uv run python lessons/0-python/1-warmup/warmup.py
"""

# A list holds values in order. Indexing starts at 0.
sizes = [10, 15, 20]
first = sizes[0]  # 10


# A function takes inputs and returns an output. Indentation marks its body.
def double(x):
    return x * 2


# A for loop visits each item in a list.
def total(numbers):
    result = 0
    for n in numbers:
        result = result + n
    return result


# zip walks through two lists together; append adds to the end of a list.
def add_pairs(xs, ys):
    result = []
    for x, y in zip(xs, ys):
        result.append(x + y)
    return result


# Exercise 1: return the height of the line at x.
def line(x, slope, intercept):
    return slope*x + intercept


# Exercise 2: return the average of a list. len(numbers) gives its length.
def average(numbers):
    return sum(numbers) / len(numbers)


# Exercise 3: return a list of the line's height at every x in xs.
# Use your line function.
def line_all(xs, slope, intercept):
    return [line(x, slope, intercept) for x in xs]


def check(name, got, expected):
    status = "ok  " if got == expected else "TODO"
    print(f"{status} {name}: got {got}, expected {expected}")


check("line", line(3, 2, 1), 7)
check("average", average([2, 4, 9]), 5)
check("line_all", line_all([0, 1, 2], 2, 1), [1, 3, 5])
