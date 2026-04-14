# Product Requirements Document (PRD)
## RL-L02: Q-Table Drone Path Navigation

**Course:** Reinforcement Learning — Bar-Ilan University  
**Instructor:** Dr. Yoram Segal  
**Author:** [Student Name]  
**Version:** 1.00  
**Date:** 2026-04-14  
**Status:** Draft — Awaiting Approval

---

## 1. Project Overview

### 1.1 Problem Statement
A drone must navigate a 2D grid environment from a start position (A) to a goal position (B). The environment contains obstacles of varying types that the drone must learn to avoid. The drone has no prior knowledge of the map — it must discover the optimal path purely through trial and error using Reinforcement Learning.

### 1.2 Solution
Implement a **Tabular Q-Learning** agent (Q-Table) that learns an optimal navigation policy by interacting with the environment over many training episodes. The system includes a graphical interface for visualizing the grid, editing obstacles, and monitoring training progress.

### 1.3 Target Audience
- Students and researchers studying Reinforcement Learning
- Course graders evaluating the assignment

### 1.4 Strategic Alignment
This project demonstrates mastery of core RL concepts: agent-environment interaction, reward shaping, exploration vs. exploitation trade-off, and policy convergence via Q-Table updates.

---

## 2. Goals and Success Metrics

### 2.1 Primary Goals
- Implement a functional Q-Table RL agent that converges to an optimal (or near-optimal) path
- Provide an interactive GUI to visualize training and the learned policy
- Allow users to edit the grid environment (add/remove obstacles)
- Demonstrate convergence through training statistics graphs

### 2.2 Key Performance Indicators (KPIs)

| KPI | Target | Measurement |
|-----|--------|-------------|
| Convergence episodes | ≤ 2000 episodes on default 10×10 grid | Episode where policy stabilizes |
| Optimal path found | Drone reaches goal B in minimum steps | Steps count post-training |
| Training speed | < 30 seconds for 5000 episodes | Wall-clock time |
| Test coverage | ≥ 85% | `pytest --cov` report |
| Linter violations | 0 | `ruff check` output |

### 2.3 Acceptance Criteria
- [ ] Drone successfully navigates from A to B after training
- [ ] Q-Table values converge (change < threshold between episodes)
- [ ] GUI displays grid with drone, obstacles, and learned path
- [ ] Convergence graph renders correctly after training
- [ ] User can edit obstacles in the GUI and retrain
- [ ] All unit tests pass with ≥ 85% coverage
- [ ] Zero Ruff linter violations
- [ ] `uv run python -m drone_rl` launches the application successfully

---

## 3. Functional Requirements

### 3.1 Grid Environment
- **FR-01:** The grid is configurable (default: 10×10 cells) via config file
- **FR-02:** Each cell can be one of: Empty, Start (A), Goal (B), Building (obstacle), Trap (penalty), Wind (directional penalty)
- **FR-03:** The drone starts at position A at the beginning of each episode
- **FR-04:** An episode ends when: (a) drone reaches B, (b) drone enters a terminal trap, or (c) max steps exceeded
- **FR-05:** The environment supports reset between episodes

### 3.2 Reward Structure
- **FR-06:** Each step taken: **−1** point (encourages shortest path)
- **FR-07:** Reaching goal B: **+10** points
- **FR-08:** Entering a Trap cell: **−100** points (terminal state)
- **FR-09:** Entering a Building cell: **not allowed** (blocked move, agent stays in place) with penalty **−1**
- **FR-10:** Wind cell: applies a directional drift with **−2** points
- **FR-11:** All reward values must be configurable in `config/setup.json`

### 3.3 Q-Learning Agent
- **FR-12:** The agent maintains a Q-Table: shape `[num_states × num_actions]`
- **FR-13:** Actions: Up, Down, Left, Right (4 discrete actions)
- **FR-14:** Q-Table update rule (Bellman equation):
  ```
  Q(s,a) ← Q(s,a) + α × [r + γ × max_a'(Q(s',a')) − Q(s,a)]
  ```
- **FR-15:** Exploration strategy: **ε-Greedy** — with probability ε choose random action, otherwise choose argmax Q
- **FR-16:** ε decays over training episodes (configurable decay rate and minimum ε)
- **FR-17:** Learning rate α, discount factor γ, and ε parameters configurable in `config/setup.json`
- **FR-18:** Q-Table is saved to file after training and can be loaded for inference

### 3.4 Graphical Interface (GUI)
- **FR-19:** Display the grid with color-coded cells:
  - Empty: white
  - Start (A): green
  - Goal (B): gold
  - Building: gray
  - Trap: red
  - Wind: light blue
  - Drone position: blue circle/icon
- **FR-20:** Display the optimal learned path as an overlay after training
- **FR-21:** Controls: Train, Stop, Reset, Load Q-Table, Save Q-Table
- **FR-22:** Allow user to click on grid cells to cycle through cell types (obstacle editor)
- **FR-23:** Display current episode number and total reward during training
- **FR-24:** Show convergence graph (total reward per episode) in a separate panel

### 3.5 Training Statistics
- **FR-25:** Record and display: rewards per episode, steps per episode, ε value over time
- **FR-26:** Plot convergence graph (matplotlib) — rewards vs. episodes
- **FR-27:** Save training results to `results/` directory as CSV and PNG

---

## 4. Non-Functional Requirements

### 4.1 Performance
- **NFR-01:** Training 5000 episodes on a 10×10 grid must complete in < 30 seconds
- **NFR-02:** GUI must remain responsive during training (non-blocking updates)

### 4.2 Code Quality
- **NFR-03:** All files ≤ 150 lines of code
- **NFR-04:** Zero Ruff linter violations
- **NFR-05:** Test coverage ≥ 85%
- **NFR-06:** OOP design — no duplicate code; shared logic in base classes or mixins
- **NFR-07:** All business logic accessible via SDK layer
- **NFR-08:** No hardcoded values — all parameters from `config/setup.json`

### 4.3 Security & Configuration
- **NFR-09:** No secrets or API keys in source code
- **NFR-10:** Configuration versioned in `config/setup.json`

### 4.4 Maintainability
- **NFR-11:** Modular architecture — environment, agent, GUI, and SDK are independent modules
- **NFR-12:** Each public function/class has a docstring
- **NFR-13:** Descriptive variable and function names

---

## 5. User Stories

| ID | As a... | I want to... | So that... |
|----|---------|--------------|------------|
| US-01 | Student | Launch the app and see the default grid | I can start experimenting immediately |
| US-02 | Student | Click "Train" and watch the drone learn | I can observe the RL training process visually |
| US-03 | Student | Edit the grid by clicking cells | I can test different environment configurations |
| US-04 | Student | See a convergence graph after training | I can verify the agent learned successfully |
| US-05 | Student | Save and reload a trained Q-Table | I don't have to retrain every time I open the app |
| US-06 | Grader | Run `uv run pytest tests/` | I can verify test coverage and correctness |

---

## 6. Constraints and Assumptions

### 6.1 Constraints
- Language: **Python 3.10+**
- Package manager: **uv only** (no pip, no conda)
- GUI: **local only** — no web/React/Full-Stack
- No external RL libraries (no gymnasium, no stable-baselines) — implement Q-Table from scratch

### 6.2 Assumptions
- Grid is fully observable (agent knows its exact position)
- Environment is deterministic except for Wind cells (optional stochastic drift)
- Single drone agent (no multi-agent)

### 6.3 Out of Scope
- Deep RL (DQN, PPO) — this assignment uses tabular Q-Table only
- 3D environments
- Multi-agent scenarios

---

## 7. Timeline and Milestones

| Milestone | Deliverable | Target |
|-----------|-------------|--------|
| M1 | PRD approved | Day 1 |
| M2 | PLAN.md + architecture | Day 2 |
| M3 | TODO.md generated | Day 2 |
| M4 | Core environment implemented + tests | Day 5 |
| M5 | Q-Learning agent + tests | Day 7 |
| M6 | GUI + training loop | Day 10 |
| M7 | Statistics, graphs, README | Day 12 |
| M8 | Final submission (GitHub + PDF) | Day 14 |
