# Drone RL — Q-Table Navigator

**Course:** Reinforcement Learning — Bar-Ilan University  
**Assignment:** RL-L02 — Q-Table Drone Path Navigation  
**Version:** 1.00

---

## Objective

A drone must navigate a 2D grid from start (A) to goal (B), learning to avoid
obstacles purely through trial-and-error using **Tabular Q-Learning**.  
The system provides an interactive pygame GUI for editing the grid, watching
training live, and inspecting the learned optimal path.

---

## Prerequisites

- Python 3.10+
- [uv](https://docs.astral.sh/uv/) package manager

Install uv (one-time):
```bash
pip install uv
```

---

## Installation

```bash
git clone <repo-url>
cd drone_rl
uv sync
```

---

## Running the App

```bash
uv run python -m drone_rl
```

A pygame window opens with a 10×10 grid and a control panel on the right.

---

## User Manual

### Grid Editor
Click any cell to cycle its type:
`Empty → Building → Trap → Wind → Goal → Start → Empty`

| Cell | Colour | Description |
|------|--------|-------------|
| Empty | White | Free space |
| Start (A) | Green | Drone spawn point |
| Goal (B) | Gold | Episode target |
| Building | Gray | Impassable obstacle |
| Trap | Red | Terminal penalty (−100) |
| Wind | Light Blue | Directional penalty (−2) |

### Control Buttons

| Button | Action |
|--------|--------|
| **Train** | Start Q-Learning in background thread |
| **Stop** | Halt training after current episode |
| **Reset** | Clear Q-Table and stats, keep grid |
| **Show Path** | Display greedy path after training |
| **Save** | Export Q-Table (`results/q_table.json`) and stats CSV |

### Stats Panel (right side)
- Live episode counter and current ε value
- Last episode total reward and step count
- Convergence graph (reward vs episodes, updates live)

---

## Algorithm — Q-Learning

**Bellman update rule** applied every step:

```
Q(s,a) ← Q(s,a) + α × [r + γ × max_{a'} Q(s',a') − Q(s,a)]
```

**ε-Greedy exploration:**
- With probability ε → random action (exploration)
- With probability 1−ε → argmax Q(s,·) (exploitation)
- ε decays each episode: `ε ← max(ε_min, ε × decay)`

---

## Configuration

All parameters live in `config/setup.json` — no hardcoded values.

```json
{
  "grid":     { "rows": 10, "cols": 10, "cell_size_px": 60 },
  "rewards":  { "step": -1, "goal": 10, "trap": -100, "wall_hit": -1, "wind": -2 },
  "agent":    { "alpha": 0.1, "gamma": 0.9, "epsilon_start": 1.0,
                "epsilon_min": 0.01, "epsilon_decay": 0.995,
                "max_steps_per_episode": 200 },
  "training": { "default_episodes": 3000, "convergence_threshold": 0.01 },
  "gui":      { "fps": 30, "stats_panel_width": 320 }
}
```

---

## File Structure

```
drone_rl/
├── src/drone_rl/
│   ├── main.py              # Entry point
│   ├── constants.py         # Colours, action indices
│   ├── sdk/sdk.py           # DroneRLSDK — single facade for all logic
│   ├── environment/
│   │   ├── cell.py          # CellType enum
│   │   ├── drone_state.py   # Position + episode info
│   │   └── grid.py          # State transitions + rewards
│   ├── agent/
│   │   ├── q_table.py       # Bellman update, save/load
│   │   └── q_agent.py       # ε-greedy policy
│   ├── training/trainer.py  # Episode loop (threaded)
│   ├── gui/
│   │   ├── renderer.py      # Grid + drone + path drawing
│   │   ├── stats_panel.py   # Live reward graph
│   │   └── input_handler.py # Mouse + buttons
│   └── shared/
│       ├── config.py        # JSON config loader
│       └── stats_collector.py
├── tests/                   # 96 unit + integration tests
├── config/setup.json
├── docs/                    # PRD, PLAN, TODO
└── results/                 # Generated CSVs, PNGs, Q-Tables
```

---

## Running Tests

```bash
uv run pytest tests/ -v
```

Expected: **96 passed**, coverage **≥ 98%**, **0 Ruff violations**.

```bash
uv run ruff check src/
```

---

## Results

After training, the following files are written to `results/`:

| File | Contents |
|------|----------|
| `training_stats.csv` | episode, reward, steps, epsilon per row |
| `q_table.json` | serialised Q-Table (load to skip retraining) |
