# PRD — Q-Table Algorithm
## RL-L02: Q-Table Drone Path Navigation

**Version:** 1.00 | **Date:** 2026-04-14

---

## 1. Algorithm Description

### 1.1 Theoretical Background
Q-Learning is a model-free, off-policy Reinforcement Learning algorithm. It learns the value of state-action pairs Q(s,a), representing the expected cumulative discounted reward when taking action `a` in state `s` and following the optimal policy thereafter.

### 1.2 Bellman Update Rule
```
Q(s,a) ← Q(s,a) + α × [r + γ × max_{a'}(Q(s',a')) − Q(s,a)]
```

| Symbol | Name | Role |
|--------|------|------|
| α | Learning rate | How fast Q-values update (0 < α ≤ 1) |
| γ | Discount factor | Weight of future rewards (0 < γ < 1) |
| r | Immediate reward | Signal from environment after action |
| s' | Next state | State reached after taking action a |
| max Q(s',·) | Greedy future value | Best known action in next state |

### 1.3 Exploration Strategy — ε-Greedy
- With probability **ε**: choose a random action (exploration)
- With probability **1−ε**: choose `argmax_a Q(s,a)` (exploitation)
- ε decays each episode: `ε ← max(ε_min, ε × decay_rate)`

---

## 2. Specific Requirements

### 2.1 Inputs
- Current state `s` (integer: `row * num_cols + col`)
- Q-Table: `np.ndarray` shape `(num_states, 4)`
- Hyperparameters: α, γ, ε (from config)

### 2.2 Outputs
- Updated Q-Table after each step
- Selected action (0=UP, 1=DOWN, 2=LEFT, 3=RIGHT)
- Convergence flag when `max_delta < threshold` for N episodes

### 2.3 Constraints
- Q-Table initialized to zeros
- Terminal states (Goal, Trap) have Q-values fixed at 0 after visit
- Max steps per episode enforced to prevent infinite loops

---

## 3. Success Criteria
- [ ] Q-values converge (stable policy) within 3000 episodes on default 10×10 grid
- [ ] Optimal path length ≤ Manhattan distance × 1.5 (near-optimal)
- [ ] ε decays from 1.0 to ≤ 0.05 by end of training
- [ ] Q-Table serializable to/from JSON file in `results/`
