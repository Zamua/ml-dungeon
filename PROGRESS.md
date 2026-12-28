# Progress

**Current:** 1-learning/6-many-inputs

| Lesson | Status | Solid | Shaky / revisit |
|---|---|---|---|
| 0-python/1-warmup | done | functions, `sum`/`len`, list comprehensions | `list * 2` repeats the list, not elementwise; revisit with NumPy arrays |
| 1-learning/1-measuring-error | done | why errors cancel, squaring, averaging (MSE), square root for units (RMSE) | not covered yet: squared vs absolute error with outliers |
| 1-learning/2-finding-the-line | done | U shape of loss vs slope; one line can't fit every point, so fitting is a balance | first guessed divisibility was why loss can't reach 0; watch prediction/actual order |
| 1-learning/3-walking-downhill | done | proposed nudge-and-compare search unprompted; step proportional to change in loss; explained divergence; saw 0.2 oscillate and converge | sign of the update; distance to the minimum vs change in loss; where the constant 9 comes from (derivative of MSE) |
| 1-learning/4-two-knobs | done | one nudge and one update per knob; larger inputs give a knob more leverage; per-knob rates; feature scaling; explained scaling back | first wanted to sum the changes, then square them; expected the best slope to stay the same after scaling the sizes |
| 1-learning/5-exact-steepness | done | why nudging can't scale to many knobs; chain rule for slope and intercept; exact gradient matches the nudge check; steepness 0 means the bottom, not zero loss | used the loss where the per-house error belonged; `zip` can only be looped over once; how the rate converts when the steepness changes units |
| 1-learning/6-many-inputs | in progress | wrote a three-input prediction by hand; steepness for a weight uses its own input | mixed up changing the input with changing the weight |
