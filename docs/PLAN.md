# Architecture & Code Plan
## RL-L02: Q-Table Drone Path Navigation

**Version:** 1.00  
**Date:** 2026-04-14  
**GUI Framework:** pygame  
**Grid:** 10×10 (configurable)

---

## 1. C4 Model

### Level 1 — Context
```
[Student] --> (Drone RL App) --> [Filesystem: config/, results/]
```

### Level 2 — Containers
```
┌─────────────────────────────────────────────┐
│               Drone RL App                  │
│                                             │
│  ┌──────────┐   ┌──────────┐   ┌─────────┐ │
│  │  pygame  │   │   SDK    │   │ Config  │ │
│  │   GUI    │──▶│  Layer   │──▶│  JSON   │ │
│  └──────────┘   └────┬─────┘   └─────────┘ │
│                      │                      │
│            ┌─────────┴──────────┐           │
│            ▼                    ▼           │
│     ┌─────────────┐    ┌──────────────┐    │
│     │ Environment │    │  QL Agent    │    │
│     │  (Grid)     │    │  (Q-Table)   │    │
│     └─────────────┘    └──────────────┘    │
└─────────────────────────────────────────────┘
```

### Level 3 — Components
```
SDK Layer
  └── DroneRLSDK
        ├── create_environment()
        ├── create_agent()
        ├── run_training()
        ├── get_optimal_path()
        └── save/load_q_table()

Environment
  ├── Grid         (state space, cell management)
  ├── Cell         (type enum + reward value)
  └── DroneState   (position, episode info)

Agent
  ├── QTable       (numpy array, update rule)
  └── QLearningAgent (ε-greedy policy, episode loop)

Training
  └── Trainer      (episode orchestration, stats collection)

GUI (pygame)
  ├── GridRenderer    (draw grid, cells, drone, path)
  ├── StatsPanel      (reward graph, episode counter)
  └── InputHandler    (mouse clicks, button events)

Shared
  ├── ConfigManager   (load/validate config JSON)
  ├── StatsCollector  (record rewards, steps, epsilon)
  └── version.py      (version constant)
```

---

## 2. File Structure

```
drone_rl/
├── src/
│   └── drone_rl/
│       ├── __init__.py
│       ├── main.py                  # Entry point: init pygame + SDK + GUI loop
│       ├── constants.py             # Immutable project constants (colors, directions)
│       ├── sdk/
│       │   ├── __init__.py
│       │   └── sdk.py               # DroneRLSDK — single entry point for all logic
│       ├── environment/
│       │   ├── __init__.py
│       │   ├── cell.py              # CellType enum + reward mapping
│       │   ├── grid.py              # Grid class — 2D state space
│       │   └── drone_state.py       # DroneState dataclass
│       ├── agent/
│       │   ├── __init__.py
│       │   ├── q_table.py           # QTable — numpy array + Bellman update
│       │   └── q_agent.py           # QLearningAgent — ε-greedy + episode logic
│       ├── training/
│       │   ├── __init__.py
│       │   └── trainer.py           # Trainer — episode loop + stats
│       ├── gui/
│       │   ├── __init__.py
│       │   ├── renderer.py          # GridRenderer — pygame draw calls
│       │   ├── stats_panel.py       # StatsPanel — live reward graph
│       │   └── input_handler.py     # InputHandler — mouse + keyboard events
│       └── shared/
│           ├── __init__.py
│           ├── config.py            # ConfigManager — load + validate JSON
│           ├── stats_collector.py   # StatsCollector — training metrics
│           └── version.py           # __version__ = "1.00"
├── tests/
│   ├── conftest.py                  # Shared fixtures
│   ├── unit/
│   │   ├── test_cell.py
│   │   ├── test_grid.py
│   │   ├── test_drone_state.py
│   │   ├── test_q_table.py
│   │   ├── test_q_agent.py
│   │   ├── test_trainer.py
│   │   ├── test_config.py
│   │   └── test_stats_collector.py
│   └── integration/
│       └── test_training_loop.py
├── config/
│   ├── setup.json                   # Grid size, rewards, RL hyperparameters
│   └── rate_limits.json             # (placeholder for API gatekeeper)
├── docs/
│   ├── PRD.md
│   ├── PLAN.md                      # this file
│   ├── TODO.md
│   └── PRD_q_table.md               # Dedicated PRD for Q-Table algorithm
├── results/                         # Saved CSVs, PNGs, Q-Tables
├── assets/                          # Sprites, icons (if any)
├── README.md
├── pyproject.toml
├── uv.lock
├── .env-example
└── .gitignore
```

---

## 3. Data Flow

### 3.1 Training Flow
```
main.py
  └── DroneRLSDK.run_training(episodes=N)
        └── Trainer.run(episodes=N)
              for each episode:
                ├── Grid.reset()  →  DroneState(pos=A)
                └── while not done:
                      ├── QLearningAgent.choose_action(state)  [ε-greedy]
                      ├── Grid.step(action)  →  (next_state, reward, done)
                      ├── QTable.update(s, a, r, s')           [Bellman]
                      ├── StatsCollector.record(reward, steps)
                      └── GridRenderer.update(state)           [pygame draw]
```

### 3.2 Inference Flow (after training)
```
DroneRLSDK.get_optimal_path()
  └── QLearningAgent.run_greedy(start=A, goal=B)
        └── for each step: argmax Q(s, ·)  →  path: List[Position]
  └── GridRenderer.draw_path(path)
```

### 3.3 GUI Event Flow
```
InputHandler.handle_events()
  ├── MOUSE_CLICK on cell  →  Grid.cycle_cell_type(pos)
  ├── BUTTON "Train"       →  SDK.run_training() [in thread]
  ├── BUTTON "Stop"        →  Trainer.stop()
  ├── BUTTON "Reset"       →  SDK.reset()
  ├── BUTTON "Save"        →  SDK.save_q_table(path)
  └── BUTTON "Load"        →  SDK.load_q_table(path)
```

---

## 4. Key Data Structures

### 4.1 Config Schema (`config/setup.json`)
```json
{
  "version": "1.00",
  "grid": {
    "rows": 10,
    "cols": 10,
    "cell_size_px": 60
  },
  "rewards": {
    "step": -1,
    "goal": 10,
    "trap": -100,
    "wall_hit": -1,
    "wind": -2
  },
  "agent": {
    "alpha": 0.1,
    "gamma": 0.9,
    "epsilon_start": 1.0,
    "epsilon_min": 0.01,
    "epsilon_decay": 0.995,
    "max_steps_per_episode": 200
  },
  "training": {
    "default_episodes": 3000,
    "convergence_threshold": 0.01,
    "save_results": true,
    "results_dir": "results/"
  },
  "gui": {
    "window_title": "Drone RL — Q-Table Navigator",
    "stats_panel_width": 320,
    "fps": 30,
    "training_render_every_n": 10
  }
}
```

### 4.2 QTable Shape
```
Q: np.ndarray  shape=(rows*cols, 4)
               axis-0: state  (flattened grid position)
               axis-1: action (0=UP, 1=DOWN, 2=LEFT, 3=RIGHT)
```

---

## 5. Architectural Decisions (ADRs)

### ADR-01: pygame over tkinter
**Decision:** Use pygame for GUI  
**Reason:** Game-like interactivity, smooth animation of drone movement, pixel-level control of rendering, better visual experience for RL visualization  
**Trade-off:** Larger dependency vs. built-in tkinter; acceptable given uv manages deps cleanly

### ADR-02: Training runs in a separate thread
**Decision:** `Trainer.run()` executes in a `threading.Thread`  
**Reason:** Keeps pygame main loop responsive (60 FPS) during long training runs  
**Trade-off:** Requires thread-safe stats updates via `threading.Lock`

### ADR-03: SDK as single entry point
**Decision:** GUI never calls environment or agent directly — only via `DroneRLSDK`  
**Reason:** Enforces clean separation; SDK can be tested independently of GUI  
**Trade-off:** Slight indirection overhead; negligible at this scale

### ADR-04: Flat state space (row*cols)
**Decision:** State = `row * num_cols + col` (integer)  
**Reason:** Enables direct Q-Table indexing without hashing; efficient for 10×10 grid (100 states)  
**Trade-off:** Doesn't generalize to continuous spaces (acceptable — tabular RL only)

### ADR-05: Convergence detection
**Decision:** Track max Q-value change per episode; declare convergence when `max_delta < threshold` for N consecutive episodes  
**Reason:** Clear, measurable stopping criterion; configurable in setup.json  
**Trade-off:** May stop early in sparse reward environments; epsilon decay mitigates this

---

## 6. Module Responsibilities (≤150 lines each)

| File | Responsibility | Est. Lines |
|------|---------------|------------|
| `sdk.py` | Facade for all operations | ~100 |
| `cell.py` | CellType enum + reward values | ~60 |
| `grid.py` | Grid state, reset, step, cell editing | ~140 |
| `drone_state.py` | Dataclass: position, done flag | ~40 |
| `q_table.py` | numpy Q-array + Bellman update | ~80 |
| `q_agent.py` | ε-greedy policy + episode logic | ~100 |
| `trainer.py` | Episode loop + thread management | ~120 |
| `renderer.py` | pygame grid + drone + path drawing | ~140 |
| `stats_panel.py` | Live reward graph (pygame surface) | ~120 |
| `input_handler.py` | Mouse/keyboard event dispatch | ~80 |
| `config.py` | JSON load + schema validation | ~80 |
| `stats_collector.py` | Record + export training metrics | ~80 |
| `main.py` | App init + pygame main loop | ~80 |
| `constants.py` | Colors, directions, string keys | ~50 |
