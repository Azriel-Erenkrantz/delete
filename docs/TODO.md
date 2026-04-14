# TODO List
## RL-L02: Q-Table Drone Path Navigation

**Version:** 1.00 | **Date:** 2026-04-14  
**Total Tasks:** 820  
**Legend:** [ ] Not started | [~] In progress | [x] Done

---

## PHASE 0 — Project Setup

### 0.1 Repository & Package Manager
- [ ] Install `uv` globally (`pip install uv` — one-time bootstrap only)
- [ ] Run `uv init drone_rl` inside project root
- [ ] Verify `pyproject.toml` was created
- [ ] Verify `uv.lock` was created
- [ ] Add `name = "drone_rl"` to `[project]` in pyproject.toml
- [ ] Add `version = "1.00"` to `[project]` in pyproject.toml
- [ ] Add `description` field to pyproject.toml
- [ ] Add `requires-python = ">=3.10"` to pyproject.toml
- [ ] Add `authors` field with student name to pyproject.toml
- [ ] Add `license = {text = "MIT"}` to pyproject.toml
- [ ] Run `uv add pygame` and verify it appears in pyproject.toml
- [ ] Run `uv add numpy` and verify it appears in pyproject.toml
- [ ] Run `uv add matplotlib` and verify it appears in pyproject.toml
- [ ] Run `uv add pytest` as dev dependency (`uv add --dev pytest`)
- [ ] Run `uv add --dev pytest-cov`
- [ ] Run `uv add --dev ruff`
- [ ] Verify `uv sync` completes without errors
- [ ] Verify virtual environment was created by uv
- [ ] Confirm `uv run python --version` outputs 3.10+

### 0.2 Directory Structure
- [ ] Create `src/drone_rl/` directory
- [ ] Create `src/drone_rl/sdk/` directory
- [ ] Create `src/drone_rl/environment/` directory
- [ ] Create `src/drone_rl/agent/` directory
- [ ] Create `src/drone_rl/training/` directory
- [ ] Create `src/drone_rl/gui/` directory
- [ ] Create `src/drone_rl/shared/` directory
- [ ] Create `tests/unit/` directory
- [ ] Create `tests/integration/` directory
- [ ] Create `config/` directory
- [ ] Create `results/` directory
- [ ] Create `assets/` directory
- [ ] Create `docs/` directory (already done)
- [ ] Verify full directory tree matches PLAN.md

### 0.3 Git & Ignore Files
- [ ] Run `git init` in project root
- [ ] Create `.gitignore` file
- [ ] Add `__pycache__/` to .gitignore
- [ ] Add `*.pyc` to .gitignore
- [ ] Add `.env` to .gitignore
- [ ] Add `.venv/` to .gitignore
- [ ] Add `results/*.csv` to .gitignore (keep .gitkeep)
- [ ] Add `results/*.png` to .gitignore
- [ ] Add `results/*.json` to .gitignore
- [ ] Add `*.egg-info/` to .gitignore
- [ ] Add `.pytest_cache/` to .gitignore
- [ ] Add `.ruff_cache/` to .gitignore
- [ ] Create `.env-example` with placeholder values
- [ ] Add `DRONE_RL_ENV=development` to .env-example
- [ ] Create `.gitkeep` in `results/` so folder is tracked
- [ ] Create `.gitkeep` in `assets/`
- [ ] Run `git add .` and `git commit -m "Initial project structure"`

### 0.4 Ruff Configuration
- [ ] Add `[tool.ruff]` section to pyproject.toml
- [ ] Set `line-length = 100` in ruff config
- [ ] Set `target-version = "py310"` in ruff config
- [ ] Add `[tool.ruff.lint]` section
- [ ] Set `select = ["E","F","W","I","N","UP","B","C4","SIM"]`
- [ ] Set `ignore = ["E501"]`
- [ ] Run `uv run ruff check src/` — should pass (empty files)

### 0.5 Pytest & Coverage Configuration
- [ ] Add `[tool.pytest.ini_options]` section to pyproject.toml
- [ ] Set `testpaths = ["tests"]`
- [ ] Set `python_files = ["test_*.py"]`
- [ ] Add `[tool.coverage.run]` section
- [ ] Set `source = ["src"]`
- [ ] Set `omit = ["src/drone_rl/main.py", "*/tests/*", "src/**/gui/*"]`
- [ ] Add `[tool.coverage.report]` section
- [ ] Set `fail_under = 85`
- [ ] Run `uv run pytest tests/` — should show "no tests collected" (OK)

---

## PHASE 1 — Shared Utilities

### 1.1 version.py
- [ ] Create `src/drone_rl/shared/version.py`
- [ ] Define `__version__ = "1.00"`
- [ ] Add module docstring explaining purpose
- [ ] Verify file is under 20 lines

### 1.2 constants.py
- [ ] Create `src/drone_rl/constants.py`
- [ ] Add module docstring
- [ ] Define `ACTIONS` dict: `{0: "UP", 1: "DOWN", 2: "LEFT", 3: "RIGHT"}`
- [ ] Define `ACTION_DELTAS` dict: `{0: (-1,0), 1: (1,0), 2: (0,-1), 3: (0,1)}`
- [ ] Define `NUM_ACTIONS = 4`
- [ ] Define color constants: `COLOR_EMPTY = (255, 255, 255)`
- [ ] Define `COLOR_START = (50, 200, 50)`
- [ ] Define `COLOR_GOAL = (255, 215, 0)`
- [ ] Define `COLOR_BUILDING = (120, 120, 120)`
- [ ] Define `COLOR_TRAP = (200, 50, 50)`
- [ ] Define `COLOR_WIND = (100, 180, 255)`
- [ ] Define `COLOR_DRONE = (30, 100, 220)`
- [ ] Define `COLOR_PATH = (255, 165, 0)`
- [ ] Define `COLOR_BACKGROUND = (30, 30, 30)`
- [ ] Define `COLOR_BUTTON = (70, 70, 70)`
- [ ] Define `COLOR_BUTTON_HOVER = (100, 100, 100)`
- [ ] Define `COLOR_BUTTON_TEXT = (240, 240, 240)`
- [ ] Define `COLOR_PANEL_BG = (20, 20, 20)`
- [ ] Define `COLOR_GRID_LINE = (60, 60, 60)`
- [ ] Define `COLOR_TEXT = (220, 220, 220)`
- [ ] Define `CELL_TYPE_KEYS` string constants for config parsing
- [ ] Verify file is under 60 lines
- [ ] Run `uv run ruff check src/drone_rl/constants.py` — 0 errors

### 1.3 ConfigManager
- [ ] Create `src/drone_rl/shared/config.py`
- [ ] Add module docstring
- [ ] Import `json`, `os`, `pathlib`
- [ ] Define `ConfigManager` class with docstring
- [ ] Add `__init__(self, config_path: str)` method with docstring
- [ ] Implement loading of JSON file in `__init__`
- [ ] Raise `FileNotFoundError` if config file missing
- [ ] Raise `ValueError` if JSON is malformed
- [ ] Implement `get(self, key: str, default=None)` method
- [ ] Implement `get_nested(self, *keys)` for nested key access
- [ ] Implement `validate_required_keys(self, required: list)` method
- [ ] Call `validate_required_keys` in `__init__` with list of required keys
- [ ] Define required keys: `grid`, `rewards`, `agent`, `training`, `gui`
- [ ] Add `@property` for `grid_rows` returning int
- [ ] Add `@property` for `grid_cols` returning int
- [ ] Add `@property` for `cell_size` returning int
- [ ] Add `@property` for `reward_step` returning float
- [ ] Add `@property` for `reward_goal` returning float
- [ ] Add `@property` for `reward_trap` returning float
- [ ] Add `@property` for `reward_wall` returning float
- [ ] Add `@property` for `reward_wind` returning float
- [ ] Add `@property` for `alpha` returning float
- [ ] Add `@property` for `gamma` returning float
- [ ] Add `@property` for `epsilon_start` returning float
- [ ] Add `@property` for `epsilon_min` returning float
- [ ] Add `@property` for `epsilon_decay` returning float
- [ ] Add `@property` for `max_steps` returning int
- [ ] Add `@property` for `default_episodes` returning int
- [ ] Add `@property` for `results_dir` returning str
- [ ] Add `@property` for `fps` returning int
- [ ] Add `@property` for `stats_panel_width` returning int
- [ ] Add `@property` for `training_render_every_n` returning int
- [ ] Verify file is under 150 lines
- [ ] Run `uv run ruff check src/drone_rl/shared/config.py` — 0 errors

### 1.4 config/setup.json
- [ ] Create `config/setup.json`
- [ ] Add `"version": "1.00"` field
- [ ] Add `"grid"` section with `rows: 10`, `cols: 10`, `cell_size_px: 60`
- [ ] Add `"rewards"` section: `step: -1`, `goal: 10`, `trap: -100`, `wall_hit: -1`, `wind: -2`
- [ ] Add `"agent"` section: `alpha: 0.1`, `gamma: 0.9`, `epsilon_start: 1.0`, `epsilon_min: 0.01`, `epsilon_decay: 0.995`, `max_steps_per_episode: 200`
- [ ] Add `"training"` section: `default_episodes: 3000`, `convergence_threshold: 0.01`, `convergence_patience: 50`, `save_results: true`, `results_dir: "results/"`
- [ ] Add `"gui"` section: `window_title`, `stats_panel_width: 320`, `fps: 30`, `training_render_every_n: 10`
- [ ] Validate JSON is parseable: `python -c "import json; json.load(open('config/setup.json'))"`

### 1.5 config/rate_limits.json
- [ ] Create `config/rate_limits.json`
- [ ] Add `"version": "1.00"` field
- [ ] Add `"services"` section with `"default"` entry (placeholder)

### 1.6 StatsCollector
- [ ] Create `src/drone_rl/shared/stats_collector.py`
- [ ] Add module docstring
- [ ] Define `StatsCollector` class with docstring
- [ ] Add `__init__` method, initialize `episode_rewards: list`, `episode_steps: list`, `epsilon_values: list`
- [ ] Implement `record(self, reward: float, steps: int, epsilon: float)` with docstring
- [ ] Implement `get_rewards(self) -> list` with docstring
- [ ] Implement `get_steps(self) -> list` with docstring
- [ ] Implement `get_epsilons(self) -> list` with docstring
- [ ] Implement `get_moving_average(self, window: int) -> list` with docstring
- [ ] Implement `reset(self)` method
- [ ] Implement `save_to_csv(self, filepath: str)` with docstring
- [ ] Use `csv` module (stdlib) for CSV writing
- [ ] Implement `get_summary(self) -> dict` returning min/max/mean reward
- [ ] Add thread lock `threading.Lock` for thread-safe `record()` calls
- [ ] Verify file is under 100 lines
- [ ] Run `uv run ruff check src/drone_rl/shared/stats_collector.py` — 0 errors

### 1.7 `__init__.py` files — Shared
- [ ] Create `src/drone_rl/shared/__init__.py`
- [ ] Export `ConfigManager` in `__all__`
- [ ] Export `StatsCollector` in `__all__`
- [ ] Add `__version__` import from version.py

---

## PHASE 2 — Environment

### 2.1 CellType (cell.py)
- [ ] Create `src/drone_rl/environment/cell.py`
- [ ] Add module docstring
- [ ] Import `Enum` from `enum`
- [ ] Define `CellType(Enum)` class with docstring
- [ ] Add member `EMPTY = "empty"`
- [ ] Add member `START = "start"`
- [ ] Add member `GOAL = "goal"`
- [ ] Add member `BUILDING = "building"`
- [ ] Add member `TRAP = "trap"`
- [ ] Add member `WIND = "wind"`
- [ ] Define `CELL_REWARDS: dict` mapping CellType to reward float
- [ ] Define `CELL_COLORS: dict` mapping CellType to RGB tuple (import from constants)
- [ ] Define `is_terminal(cell_type: CellType) -> bool` function with docstring
- [ ] Define `is_passable(cell_type: CellType) -> bool` function with docstring
- [ ] Define `CYCLE_ORDER: list` for obstacle editor cycling
- [ ] Verify file is under 70 lines
- [ ] Run `uv run ruff check src/drone_rl/environment/cell.py` — 0 errors

### 2.2 DroneState (drone_state.py)
- [ ] Create `src/drone_rl/environment/drone_state.py`
- [ ] Add module docstring
- [ ] Import `dataclass` from `dataclasses`
- [ ] Define `Position` dataclass with `row: int`, `col: int`
- [ ] Add `__eq__` based on row and col
- [ ] Add `to_state_index(self, num_cols: int) -> int` method
- [ ] Define `DroneState` dataclass with docstring
- [ ] Add field `position: Position`
- [ ] Add field `done: bool = False`
- [ ] Add field `total_reward: float = 0.0`
- [ ] Add field `steps: int = 0`
- [ ] Add `is_done(self) -> bool` property
- [ ] Verify file is under 50 lines
- [ ] Run `uv run ruff check src/drone_rl/environment/drone_state.py` — 0 errors

### 2.3 Grid (grid.py)
- [ ] Create `src/drone_rl/environment/grid.py`
- [ ] Add module docstring
- [ ] Import `numpy`, `CellType`, `DroneState`, `Position`, `ACTION_DELTAS` from constants
- [ ] Import `ConfigManager`
- [ ] Define `Grid` class with docstring
- [ ] Implement `__init__(self, config: ConfigManager)` with docstring
- [ ] Initialize `self.rows` and `self.cols` from config
- [ ] Initialize `self._cells: np.ndarray` of CellType (shape rows×cols), fill EMPTY
- [ ] Set default start position (0,0) as CellType.START
- [ ] Set default goal position (rows-1, cols-1) as CellType.GOAL
- [ ] Store start and goal positions
- [ ] Implement `reset(self) -> DroneState` with docstring
- [ ] `reset` creates new DroneState at start position, returns it
- [ ] Implement `get_cell(self, row: int, col: int) -> CellType` with docstring
- [ ] Implement `set_cell(self, row: int, col: int, cell_type: CellType)` with docstring
- [ ] Prevent overwriting START or GOAL cells in `set_cell`
- [ ] Implement `cycle_cell_type(self, row: int, col: int)` with docstring
- [ ] Use `CYCLE_ORDER` from cell.py in cycle logic
- [ ] Implement `step(self, state: DroneState, action: int) -> tuple[DroneState, float, bool]`
- [ ] `step` applies `ACTION_DELTAS[action]` to get new position
- [ ] Check bounds: if out of bounds, stay and apply wall penalty
- [ ] Check BUILDING: if building, stay and apply wall penalty
- [ ] Otherwise move drone to new position
- [ ] Calculate reward based on CellType of new position
- [ ] Set `done=True` if GOAL or TRAP reached
- [ ] Return `(new_state, reward, done)`
- [ ] Implement `num_states(self) -> int` property
- [ ] Implement `is_valid_position(self, row: int, col: int) -> bool`
- [ ] Implement `get_all_cells(self) -> np.ndarray` returning copy of cells array
- [ ] Implement `set_start(self, row: int, col: int)` with docstring
- [ ] Implement `set_goal(self, row: int, col: int)` with docstring
- [ ] Verify file is under 150 lines
- [ ] Run `uv run ruff check src/drone_rl/environment/grid.py` — 0 errors

### 2.4 `__init__.py` — Environment
- [ ] Create `src/drone_rl/environment/__init__.py`
- [ ] Export `Grid`, `CellType`, `DroneState`, `Position` in `__all__`

---

## PHASE 3 — Q-Learning Agent

### 3.1 QTable (q_table.py)
- [ ] Create `src/drone_rl/agent/q_table.py`
- [ ] Add module docstring
- [ ] Import `numpy`, `json`, `pathlib`
- [ ] Define `QTable` class with docstring
- [ ] Implement `__init__(self, num_states: int, num_actions: int)` with docstring
- [ ] Initialize `self._table = np.zeros((num_states, num_actions))`
- [ ] Implement `get_q_values(self, state: int) -> np.ndarray` with docstring
- [ ] Implement `get_max_q(self, state: int) -> float` with docstring
- [ ] Implement `get_best_action(self, state: int) -> int` with docstring
- [ ] Implement `update(self, state, action, reward, next_state, alpha, gamma)` with docstring
- [ ] Implement Bellman update formula in `update`
- [ ] Implement `get_max_delta(self, prev_table: np.ndarray) -> float` with docstring
- [ ] Implement `copy_table(self) -> np.ndarray` returning copy of table
- [ ] Implement `save(self, filepath: str)` serializing table to JSON with docstring
- [ ] Implement `load(self, filepath: str)` loading table from JSON with docstring
- [ ] Raise `ValueError` in `load` if shape mismatch
- [ ] Implement `reset(self)` zeroing all Q-values
- [ ] Verify file is under 100 lines
- [ ] Run `uv run ruff check src/drone_rl/agent/q_table.py` — 0 errors

### 3.2 QLearningAgent (q_agent.py)
- [ ] Create `src/drone_rl/agent/q_agent.py`
- [ ] Add module docstring
- [ ] Import `numpy`, `random`, `QTable`, `ConfigManager`
- [ ] Define `QLearningAgent` class with docstring
- [ ] Implement `__init__(self, num_states: int, config: ConfigManager)` with docstring
- [ ] Initialize `self.q_table = QTable(num_states, NUM_ACTIONS)`
- [ ] Initialize `self.epsilon` from config
- [ ] Store `alpha`, `gamma`, `epsilon_min`, `epsilon_decay` from config
- [ ] Implement `choose_action(self, state: int) -> int` with docstring
- [ ] Implement ε-greedy logic in `choose_action`
- [ ] Implement `update(self, state, action, reward, next_state)` with docstring
- [ ] Delegate to `self.q_table.update(...)` in `update`
- [ ] Implement `decay_epsilon(self)` with docstring
- [ ] Apply `epsilon = max(epsilon_min, epsilon * decay_rate)` in `decay_epsilon`
- [ ] Implement `get_greedy_path(self, start_state: int, goal_state: int, max_steps: int) -> list` with docstring
- [ ] `get_greedy_path` follows argmax Q until goal or max_steps
- [ ] Return list of state indices representing path
- [ ] Implement `reset(self)` resetting Q-table and epsilon
- [ ] Implement `save(self, filepath: str)` delegating to q_table.save
- [ ] Implement `load(self, filepath: str)` delegating to q_table.load
- [ ] Verify file is under 110 lines
- [ ] Run `uv run ruff check src/drone_rl/agent/q_agent.py` — 0 errors

### 3.3 `__init__.py` — Agent
- [ ] Create `src/drone_rl/agent/__init__.py`
- [ ] Export `QLearningAgent`, `QTable` in `__all__`

---

## PHASE 4 — Training

### 4.1 Trainer (trainer.py)
- [ ] Create `src/drone_rl/training/trainer.py`
- [ ] Add module docstring
- [ ] Import `threading`, `Grid`, `QLearningAgent`, `StatsCollector`, `ConfigManager`
- [ ] Define `Trainer` class with docstring
- [ ] Implement `__init__(self, grid, agent, stats, config)` with docstring
- [ ] Initialize `self._running = False`
- [ ] Initialize `self._thread: threading.Thread = None`
- [ ] Initialize `self._lock = threading.Lock()`
- [ ] Initialize `self.current_episode = 0`
- [ ] Initialize `self.on_episode_done` callback (callable or None)
- [ ] Initialize `self.on_training_done` callback (callable or None)
- [ ] Implement `start(self, episodes: int)` launching training in thread with docstring
- [ ] `start` creates and starts `threading.Thread(target=self._run, args=(episodes,))`
- [ ] Implement `stop(self)` setting `_running = False` with docstring
- [ ] Implement `is_running(self) -> bool` with docstring
- [ ] Implement `_run(self, episodes: int)` private training loop with docstring
- [ ] `_run` sets `_running = True`
- [ ] `_run` iterates episodes while `_running`
- [ ] Each episode: reset grid, run steps, update Q-table, decay epsilon
- [ ] Record stats with StatsCollector after each episode
- [ ] Call `on_episode_done` callback if set
- [ ] Detect convergence using `max_delta < threshold` for patience N
- [ ] Stop early if converged
- [ ] Set `_running = False` and call `on_training_done` when done
- [ ] Keep `_run` under 60 lines — split to `_run_episode` helper
- [ ] Implement `_run_episode(self) -> tuple[float, int]` returning total_reward, steps
- [ ] Verify trainer.py total under 130 lines
- [ ] Run `uv run ruff check src/drone_rl/training/trainer.py` — 0 errors

### 4.2 `__init__.py` — Training
- [ ] Create `src/drone_rl/training/__init__.py`
- [ ] Export `Trainer` in `__all__`

---

## PHASE 5 — SDK Layer

### 5.1 DroneRLSDK (sdk.py)
- [ ] Create `src/drone_rl/sdk/sdk.py`
- [ ] Add module docstring
- [ ] Import `Grid`, `QLearningAgent`, `Trainer`, `StatsCollector`, `ConfigManager`
- [ ] Import `pathlib`, `os`
- [ ] Define `DroneRLSDK` class with docstring — "Single entry point for all business logic"
- [ ] Implement `__init__(self, config_path: str)` with docstring
- [ ] Load `ConfigManager` in `__init__`
- [ ] Create `Grid` instance in `__init__`
- [ ] Create `QLearningAgent` instance in `__init__`
- [ ] Create `StatsCollector` instance in `__init__`
- [ ] Create `Trainer` instance in `__init__`
- [ ] Implement `start_training(self, episodes: int = None, on_episode_done=None, on_done=None)` with docstring
- [ ] Set callbacks on Trainer before calling `trainer.start()`
- [ ] Implement `stop_training(self)` delegating to trainer.stop with docstring
- [ ] Implement `is_training(self) -> bool` with docstring
- [ ] Implement `reset(self)` resetting grid, agent, stats with docstring
- [ ] Implement `get_optimal_path(self) -> list[tuple]` with docstring
- [ ] Use `agent.get_greedy_path` and convert state indices to (row,col) tuples
- [ ] Implement `set_cell(self, row: int, col: int, cell_type)` with docstring
- [ ] Implement `cycle_cell(self, row: int, col: int)` with docstring
- [ ] Implement `get_grid_cells(self)` returning grid cells array with docstring
- [ ] Implement `save_q_table(self, filepath: str)` with docstring
- [ ] Implement `load_q_table(self, filepath: str)` with docstring
- [ ] Implement `get_stats(self) -> dict` returning summary from stats_collector with docstring
- [ ] Implement `get_rewards_history(self) -> list` with docstring
- [ ] Implement `get_config(self) -> ConfigManager` with docstring
- [ ] Verify file is under 120 lines
- [ ] Run `uv run ruff check src/drone_rl/sdk/sdk.py` — 0 errors

### 5.2 `__init__.py` — SDK
- [ ] Create `src/drone_rl/sdk/__init__.py`
- [ ] Export `DroneRLSDK` in `__all__`

---

## PHASE 6 — GUI (pygame)

### 6.1 InputHandler (input_handler.py)
- [ ] Create `src/drone_rl/gui/input_handler.py`
- [ ] Add module docstring
- [ ] Import `pygame`
- [ ] Define `Button` dataclass: `rect`, `label`, `callback`
- [ ] Define `InputHandler` class with docstring
- [ ] Implement `__init__(self, sdk, buttons: list[Button])` with docstring
- [ ] Implement `handle_events(self) -> bool` returning False if quit event with docstring
- [ ] Handle `pygame.QUIT` event
- [ ] Handle `pygame.KEYDOWN` — ESC quits
- [ ] Handle `pygame.MOUSEBUTTONDOWN` on grid cells (left click = cycle cell type)
- [ ] Handle `pygame.MOUSEBUTTONDOWN` on buttons (call button.callback)
- [ ] Implement `is_on_grid(self, mouse_pos, grid_rect) -> tuple[int,int] | None` with docstring
- [ ] Convert pixel position to (row, col) using cell_size
- [ ] Implement `draw_buttons(self, surface)` with docstring
- [ ] Draw each button rect with color, hover state, and label text
- [ ] Detect hover state by comparing mouse pos to button rect
- [ ] Verify file is under 90 lines
- [ ] Run `uv run ruff check src/drone_rl/gui/input_handler.py` — 0 errors

### 6.2 GridRenderer (renderer.py)
- [ ] Create `src/drone_rl/gui/renderer.py`
- [ ] Add module docstring
- [ ] Import `pygame`, `numpy`, `CellType`, `constants`
- [ ] Define `GridRenderer` class with docstring
- [ ] Implement `__init__(self, surface, config, grid_offset: tuple)` with docstring
- [ ] Store `cell_size`, `rows`, `cols`, `grid_offset`
- [ ] Implement `draw_grid(self, cells: np.ndarray)` with docstring
- [ ] Draw background rect for grid area
- [ ] Iterate all cells and draw colored rectangles
- [ ] Draw grid lines over cells
- [ ] Draw cell labels (A, B) on start and goal
- [ ] Implement `draw_drone(self, row: int, col: int)` with docstring
- [ ] Draw drone as filled circle with `COLOR_DRONE`
- [ ] Implement `draw_path(self, path: list[tuple])` with docstring
- [ ] Draw path as sequence of colored arrows or highlighted cells
- [ ] Implement `draw_cell_highlight(self, row: int, col: int, color)` with docstring
- [ ] Implement `cell_rect(self, row: int, col: int) -> pygame.Rect` helper with docstring
- [ ] Implement `draw_wind_arrows(self, cells)` with docstring
- [ ] Draw small arrow icons on WIND cells
- [ ] Verify file is under 150 lines
- [ ] Run `uv run ruff check src/drone_rl/gui/renderer.py` — 0 errors

### 6.3 StatsPanel (stats_panel.py)
- [ ] Create `src/drone_rl/gui/stats_panel.py`
- [ ] Add module docstring
- [ ] Import `pygame`, `matplotlib`, `matplotlib.backends.backend_agg`
- [ ] Define `StatsPanel` class with docstring
- [ ] Implement `__init__(self, surface, rect: pygame.Rect, config)` with docstring
- [ ] Implement `draw(self, rewards: list, epsilon: float, episode: int, is_training: bool)` with docstring
- [ ] Draw panel background
- [ ] Draw episode counter text
- [ ] Draw current epsilon value text
- [ ] Draw training status (Training... / Idle / Converged)
- [ ] Render reward graph using matplotlib embedded in pygame surface
- [ ] Plot rewards per episode as line chart
- [ ] Plot moving average (window=50) as overlay
- [ ] Add axis labels and title to graph
- [ ] Convert matplotlib figure to pygame surface using `FigureCanvasAgg`
- [ ] Blit graph surface onto stats panel
- [ ] Implement `_render_graph(self, rewards: list) -> pygame.Surface` private with docstring
- [ ] Close matplotlib figure after rendering to prevent memory leak
- [ ] Implement `draw_legend(self, surface)` with docstring
- [ ] Draw color-coded cell type legend at bottom of panel
- [ ] Verify file is under 140 lines
- [ ] Run `uv run ruff check src/drone_rl/gui/stats_panel.py` — 0 errors

### 6.4 `__init__.py` — GUI
- [ ] Create `src/drone_rl/gui/__init__.py`
- [ ] Export `GridRenderer`, `StatsPanel`, `InputHandler` in `__all__`

---

## PHASE 7 — Main Entry Point

### 7.1 `__init__.py` — drone_rl package
- [ ] Create `src/drone_rl/__init__.py`
- [ ] Set `__version__` imported from shared.version
- [ ] Set `__all__ = ["DroneRLSDK"]`
- [ ] Add package docstring

### 7.2 main.py
- [ ] Create `src/drone_rl/main.py`
- [ ] Add module docstring
- [ ] Import `pygame`, `sys`, `DroneRLSDK`, `GridRenderer`, `StatsPanel`, `InputHandler`
- [ ] Import `ConfigManager`
- [ ] Define `main()` function with docstring
- [ ] Initialize `ConfigManager` with `"config/setup.json"`
- [ ] Initialize `DroneRLSDK` with config path
- [ ] Call `pygame.init()`
- [ ] Create window: width = `cols * cell_size + stats_panel_width`, height = `rows * cell_size`
- [ ] Set window caption from config
- [ ] Create `GridRenderer` instance
- [ ] Create `StatsPanel` instance with right-side rect
- [ ] Define buttons: Train, Stop, Reset, Save Q-Table, Load Q-Table
- [ ] Create `InputHandler` with sdk and buttons
- [ ] Define `on_episode_done` callback updating display every N episodes
- [ ] Define `on_training_done` callback computing and drawing optimal path
- [ ] Start pygame clock with `pygame.time.Clock()`
- [ ] Enter main game loop: handle events → draw grid → draw drone → draw stats → flip display
- [ ] Pass episode done and training done callbacks to `sdk.start_training()`
- [ ] Handle quit: call `pygame.quit()` and `sys.exit()`
- [ ] Add `if __name__ == "__main__": main()` guard
- [ ] Add entry point to pyproject.toml: `drone_rl = "drone_rl.main:main"`
- [ ] Verify `uv run python -m drone_rl` launches window
- [ ] Verify file is under 90 lines
- [ ] Run `uv run ruff check src/drone_rl/main.py` — 0 errors

---

## PHASE 8 — Unit Tests

### 8.1 conftest.py
- [ ] Create `tests/conftest.py`
- [ ] Add docstring
- [ ] Create `config_fixture` pytest fixture returning ConfigManager with test config
- [ ] Create `grid_fixture` pytest fixture returning Grid with test config
- [ ] Create `agent_fixture` pytest fixture returning QLearningAgent
- [ ] Create `stats_fixture` pytest fixture returning StatsCollector
- [ ] Create `sdk_fixture` pytest fixture returning DroneRLSDK
- [ ] Use `tmp_path` for test config file path

### 8.2 test_cell.py
- [ ] Create `tests/unit/test_cell.py`
- [ ] Add docstring
- [ ] Test `CellType` has all 6 members
- [ ] Test `CELL_REWARDS` contains entry for each CellType
- [ ] Test `CELL_REWARDS[CellType.GOAL] == 10` (matches config default)
- [ ] Test `is_terminal(CellType.TRAP)` returns True
- [ ] Test `is_terminal(CellType.GOAL)` returns True
- [ ] Test `is_terminal(CellType.EMPTY)` returns False
- [ ] Test `is_passable(CellType.BUILDING)` returns False
- [ ] Test `is_passable(CellType.EMPTY)` returns True
- [ ] Test `CYCLE_ORDER` is a list of CellType
- [ ] Test `CELL_COLORS` has entry for each CellType
- [ ] Run `uv run pytest tests/unit/test_cell.py -v` — all pass

### 8.3 test_drone_state.py
- [ ] Create `tests/unit/test_drone_state.py`
- [ ] Test `Position(2, 3).to_state_index(10) == 23`
- [ ] Test `Position(0, 0).to_state_index(10) == 0`
- [ ] Test `Position(9, 9).to_state_index(10) == 99`
- [ ] Test `Position(1,2) == Position(1,2)`
- [ ] Test `Position(1,2) != Position(1,3)`
- [ ] Test `DroneState` default `done == False`
- [ ] Test `DroneState` default `total_reward == 0.0`
- [ ] Test `DroneState.is_done` returns True when `done=True`
- [ ] Run `uv run pytest tests/unit/test_drone_state.py -v` — all pass

### 8.4 test_grid.py
- [ ] Create `tests/unit/test_grid.py`
- [ ] Test grid initializes with correct dimensions (10×10)
- [ ] Test default start cell is CellType.START
- [ ] Test default goal cell is CellType.GOAL
- [ ] Test `reset()` returns DroneState at start position
- [ ] Test `reset()` resets done=False
- [ ] Test `get_cell(0,0)` returns CellType.START
- [ ] Test `set_cell` sets non-start/goal cell correctly
- [ ] Test `set_cell` raises or ignores when setting START cell
- [ ] Test `step` with valid move returns new DroneState
- [ ] Test `step` into BUILDING stays in place and applies wall penalty
- [ ] Test `step` out of bounds stays in place and applies wall penalty
- [ ] Test `step` into GOAL returns done=True and reward=+10
- [ ] Test `step` into TRAP returns done=True and reward=-100
- [ ] Test `step` regular move applies -1 reward
- [ ] Test `step` into WIND applies -2 reward
- [ ] Test `num_states` returns 100 for 10×10
- [ ] Test `is_valid_position` with valid pos returns True
- [ ] Test `is_valid_position` with out-of-bounds returns False
- [ ] Test `cycle_cell_type` changes cell type correctly
- [ ] Test `cycle_cell_type` does not change START or GOAL
- [ ] Run `uv run pytest tests/unit/test_grid.py -v` — all pass

### 8.5 test_q_table.py
- [ ] Create `tests/unit/test_q_table.py`
- [ ] Test QTable initializes to all zeros
- [ ] Test `get_q_values(state)` returns array of length 4
- [ ] Test `get_max_q(state)` returns 0.0 on fresh table
- [ ] Test `get_best_action(state)` returns int in range [0,3]
- [ ] Test `update` changes Q-value correctly (manual Bellman calculation)
- [ ] Test `update` with alpha=1.0, gamma=0.0: Q(s,a) = r exactly
- [ ] Test `update` with alpha=1.0, gamma=0.9: check formula result
- [ ] Test `copy_table` returns array equal to internal table
- [ ] Test `copy_table` is a copy (modifying it doesn't affect original)
- [ ] Test `get_max_delta` returns 0.0 when comparing identical tables
- [ ] Test `get_max_delta` returns correct max difference
- [ ] Test `reset` sets all values to 0
- [ ] Test `save` creates a JSON file
- [ ] Test `load` restores correct values from saved file
- [ ] Test `load` raises ValueError on shape mismatch
- [ ] Run `uv run pytest tests/unit/test_q_table.py -v` — all pass

### 8.6 test_q_agent.py
- [ ] Create `tests/unit/test_q_agent.py`
- [ ] Test agent initializes with correct epsilon (=epsilon_start)
- [ ] Test `choose_action` returns int in [0,3]
- [ ] Test with epsilon=1.0: action is random (test distribution over many calls)
- [ ] Test with epsilon=0.0: action is argmax Q
- [ ] Test `update` updates Q-table (value changes from 0)
- [ ] Test `decay_epsilon` reduces epsilon
- [ ] Test `decay_epsilon` never goes below epsilon_min
- [ ] Test `get_greedy_path` returns list of ints
- [ ] Test `get_greedy_path` starts at start_state
- [ ] Test `get_greedy_path` terminates at goal_state when Q-table is optimal (mock)
- [ ] Test `get_greedy_path` stops at max_steps if goal unreachable
- [ ] Test `reset` restores epsilon to initial value
- [ ] Run `uv run pytest tests/unit/test_q_agent.py -v` — all pass

### 8.7 test_trainer.py
- [ ] Create `tests/unit/test_trainer.py`
- [ ] Test `Trainer` initializes with `is_running() == False`
- [ ] Test `start` launches training thread
- [ ] Test `is_running()` returns True while training
- [ ] Test `stop` stops training within 1 second
- [ ] Test `is_running()` returns False after stop
- [ ] Test stats are recorded after training (rewards list non-empty)
- [ ] Test on_episode_done callback is called (mock callback)
- [ ] Test on_training_done callback is called after training ends
- [ ] Test convergence detection triggers early stop
- [ ] Run `uv run pytest tests/unit/test_trainer.py -v` — all pass

### 8.8 test_config.py
- [ ] Create `tests/unit/test_config.py`
- [ ] Test `ConfigManager` loads valid JSON without error
- [ ] Test `ConfigManager` raises `FileNotFoundError` for missing file
- [ ] Test `ConfigManager` raises `ValueError` for malformed JSON
- [ ] Test `ConfigManager` raises `ValueError` for missing required key
- [ ] Test `config.grid_rows` returns 10
- [ ] Test `config.grid_cols` returns 10
- [ ] Test `config.alpha` returns 0.1
- [ ] Test `config.gamma` returns 0.9
- [ ] Test `config.epsilon_start` returns 1.0
- [ ] Test `config.reward_goal` returns 10
- [ ] Test `config.reward_trap` returns -100
- [ ] Test `get_nested("grid", "rows")` returns 10
- [ ] Test `get("nonexistent_key", default=42)` returns 42
- [ ] Run `uv run pytest tests/unit/test_config.py -v` — all pass

### 8.9 test_stats_collector.py
- [ ] Create `tests/unit/test_stats_collector.py`
- [ ] Test `StatsCollector` initializes with empty lists
- [ ] Test `record` appends to rewards, steps, epsilons
- [ ] Test `get_rewards` returns recorded rewards
- [ ] Test `get_moving_average` with window=3 returns correct values
- [ ] Test `get_moving_average` handles list shorter than window
- [ ] Test `reset` clears all lists
- [ ] Test `save_to_csv` creates file with correct headers
- [ ] Test `save_to_csv` file has correct number of rows
- [ ] Test `get_summary` returns dict with min, max, mean
- [ ] Test thread safety: concurrent `record` calls don't corrupt data
- [ ] Run `uv run pytest tests/unit/test_stats_collector.py -v` — all pass

### 8.10 Integration Test
- [ ] Create `tests/integration/test_training_loop.py`
- [ ] Test full training loop on small 5×5 grid for 100 episodes
- [ ] Verify rewards list has 100 entries after training
- [ ] Verify Q-table is non-zero after training
- [ ] Verify drone can find path from start to goal after training
- [ ] Verify path length is > 0 and ≤ max_steps
- [ ] Run `uv run pytest tests/integration/ -v` — all pass

---

## PHASE 9 — Full Test Suite & Coverage

- [ ] Run `uv run pytest tests/ --cov=src --cov-report=term-missing`
- [ ] Verify coverage ≥ 85%
- [ ] If coverage < 85%: identify uncovered lines and add tests
- [ ] Run `uv run ruff check src/` — 0 errors
- [ ] Run `uv run ruff check tests/` — 0 errors
- [ ] Fix any remaining linter warnings
- [ ] Re-run full test suite — all pass
- [ ] Save coverage report to `results/coverage_report.txt`

---

## PHASE 10 — Results & Visualization

- [ ] Implement `save_results` in Trainer: save rewards CSV to `results/`
- [ ] Implement `save_convergence_plot` saving matplotlib PNG to `results/`
- [ ] Verify CSV has columns: episode, total_reward, steps, epsilon
- [ ] Verify PNG graph has title, axis labels, legend
- [ ] Test `save_results` creates files in results/ directory
- [ ] Implement `save_q_table` saving trained Q-table JSON to `results/`
- [ ] Test loading saved Q-table and running inference
- [ ] Run full training session (3000 episodes) and verify results saved
- [ ] Verify optimal path found after training on default grid

---

## PHASE 11 — README & Documentation

- [ ] Create `README.md` at project root
- [ ] Add project title and course information
- [ ] Add copyright notice with student name and BIU RL course
- [ ] Add "Objective" section describing the project
- [ ] Add "Installation" section: prerequisites (Python 3.10+, uv)
- [ ] Add step-by-step install: `git clone`, `uv sync`
- [ ] Add "Running the App" section: `uv run python -m drone_rl`
- [ ] Add "User Manual" section: how to use the GUI
- [ ] Explain Train button behavior
- [ ] Explain obstacle editor (click to cycle cell types)
- [ ] Explain Stop, Reset, Save, Load buttons
- [ ] Explain stats panel and convergence graph
- [ ] Add "Config File" section explaining all parameters in setup.json
- [ ] Add "File Structure" section with directory tree
- [ ] Add "Running Tests" section: `uv run pytest tests/ --cov=src`
- [ ] Add screenshot of GUI to `assets/screenshot.png`
- [ ] Reference screenshot in README
- [ ] Add "Algorithm" section briefly explaining Q-Learning
- [ ] Verify README is clear and complete

---

## PHASE 12 — Final Checklist

- [ ] All files ≤ 150 lines of code
- [ ] All public functions have docstrings
- [ ] All classes have docstrings
- [ ] All modules have docstrings
- [ ] Zero Ruff violations: `uv run ruff check src/`
- [ ] Test coverage ≥ 85%: `uv run pytest --cov=src`
- [ ] All tests pass: `uv run pytest tests/ -v`
- [ ] No hardcoded values in source code
- [ ] No API keys or secrets in source code
- [ ] `config/setup.json` contains all configurable values
- [ ] `.env-example` exists
- [ ] `.gitignore` is complete
- [ ] `uv.lock` is committed
- [ ] `pyproject.toml` is complete and valid
- [ ] `README.md` is complete
- [ ] `docs/PRD.md` is complete
- [ ] `docs/PLAN.md` is complete
- [ ] `docs/TODO.md` is complete (this file)
- [ ] `docs/PRD_q_table.md` is complete
- [ ] `results/` contains training output after a run
- [ ] App launches with `uv run python -m drone_rl`
- [ ] Drone learns to navigate after training
- [ ] Optimal path displayed correctly after training
- [ ] GitHub repository is up to date
- [ ] Final PDF submitted on Moodle with GitHub link
