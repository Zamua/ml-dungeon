# Progress

**Current:** 1-learning/4-two-knobs

| Lesson | Status | Solid | Shaky / revisit |
|---|---|---|---|
| 0-python/1-warmup | done | functions, `sum`/`len`, list comprehensions | `list * 2` repeats the list, not elementwise; revisit with NumPy arrays |
| 1-learning/1-measuring-error | done | why errors cancel, squaring, averaging (MSE), square root for units (RMSE) | not covered yet: squared vs absolute error with outliers |
| 1-learning/2-finding-the-line | done | U shape of loss vs slope; one line can't fit every point, so fitting is a balance | first guessed divisibility was why loss can't reach 0; watch prediction/actual order |
| 1-learning/3-walking-downhill | done | proposed nudge-and-compare search unprompted; step proportional to change in loss; explained divergence; saw 0.2 oscillate and converge | sign of the update; distance to the minimum vs change in loss; where the constant 9 comes from (derivative of MSE) |
| 1-learning/4-two-knobs | in progress | nudge each knob independently, one update per knob | first wanted to sum the changes, then square them; the sign carries direction |
