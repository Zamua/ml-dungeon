# ML from scratch

Learning machine learning by building it, from fitting a line to modern models.

## Path

0. Python warm-up
1. Learning: linear and logistic regression, gradient descent
2. Generalization: overfitting, regularization, trees, boosting
3. Neural nets: autograd and an MLP in NumPy
4. Deep learning: PyTorch, optimizers, normalization, CNNs, residuals
5. Sequences: bigrams, RNNs, attention, a small GPT
6. Modern LLMs: tokenization, KV cache, RoPE, LoRA, MoE
7. RL and alignment: bandits, policy gradients, PPO, DPO, GRPO
8. Generative models and current topics: VAEs, diffusion, flow matching, agents, interpretability

## Run

Install [uv](https://docs.astral.sh/uv/), then:

    uv run python lessons/0-python/1-warmup/warmup.py

Lessons live in `lessons/<part>/<lesson>/`, with parts numbered as in the path above. Lesson 1.2 is the second lesson of part 1. Progress is tracked in `PROGRESS.md`.
