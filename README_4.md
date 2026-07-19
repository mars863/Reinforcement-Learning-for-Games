# Details
intern ID = CITS4273 Full Name = Arshad Alom No. of Weeks = 6 Weeks Project Name = Reinforcement Learning for game
# Tic-Tac-Toe Q-Learning Agent

A reinforcement learning project where an agent learns to play Tic-Tac-Toe from scratch using **tabular Q-Learning**, with no prior knowledge of game strategy. The agent improves purely through repeated self-play against a random opponent, guided by rewards.

## Project Structure

```
├── environment.py   # Game environment (board, rules, win/draw checks, step function)
├── agent.py         # Q-Learning agent (Q-table, epsilon-greedy policy, learning update)
├── train.py         # Trains the agent over many episodes and saves the Q-table
├── play.py          # Lets a human play against the trained agent
└── q_table.pkl      # Learned Q-values (created after training)
```

## How It Works

### 1. Environment (`environment.py`)
The `Env` class represents the Tic-Tac-Toe board as a 3x3 grid, with positions numbered 1–9:

```
| 1 | 2 | 3 |
| 4 | 5 | 6 |
| 7 | 8 | 9 |
```

Key methods:
- `reset()` — starts a new game with all cells empty.
- `available_actions()` — returns the list of open positions.
- `get_state(symbol)` — returns the board as a tuple (used as a dictionary key for the Q-table), optionally paired with whose turn it is.
- `make_move(action, symbol)` — places `"X"` or `"O"` on the board.
- `check_winner(symbol)` — checks all rows, columns, and both diagonals.
- `is_draw()` — true when the board is full and nobody has won.
- `step(action, symbol)` — plays one move and returns `(next_state, reward, done)`:
  - `-1` for an invalid move (cell already taken)
  - `+1` for a winning move
  - `0` for a draw or a move that doesn't end the game

### 2. Agent (`agent.py`)
The `QLearningAgent` class maintains a **Q-table**: a dictionary mapping each board state to 9 Q-values (one per cell).

- **Epsilon-greedy action selection** (`choose_action`): with probability `epsilon`, the agent picks a random move (exploration); otherwise it picks the move with the highest known Q-value (exploitation).
- **Q-value update** (`update_q_value`) uses the standard Q-Learning update rule:

  ```
  Q(s,a) ← Q(s,a) + α [ r + γ · max(Q(s', ·)) − Q(s,a) ]
  ```

  where `α` = learning rate (0.1), `γ` = discount factor (0.9).
- **Epsilon decay** (`decay_epsilon`): epsilon starts at `1.0` and decays by a factor of `0.995` after every game, down to a floor of `0.01`, so the agent explores heavily early on and increasingly relies on learned knowledge later.

### 3. Training (`train.py`)
Runs 50,000 self-play episodes:
- The agent always plays **X** and learns from every move it makes.
- The opponent (**O**) plays uniformly at random, acting as a moving but unbiased training partner.
- Players alternate turns; after each of the agent's moves, the Q-table is updated using the reward returned by the environment.
- Progress (current epsilon) is printed every 1,000 episodes.
- The final Q-table is saved to `q_table.pkl` using `pickle`.

### 4. Playing (`play.py`)
Loads the trained `q_table.pkl` and lets a human (playing **X**) play against the AI (playing **O**, exploiting its learned Q-table). The board is displayed after every move, and the game reports a win or draw.

## Running the Project

```bash
# 1. Train the agent (creates q_table.pkl)
python train.py

# 2. Play against the trained agent
python play.py
```

## Notes / Known Issues

- **`play.py` always assigns the AI's turn to `epsilon`-greedy `choose_action`**, so a very small fraction of AI moves will still be random exploration rather than pure exploitation. This is expected since `agent.epsilon` is not reset to 0 before play — for stronger play, set `agent.epsilon = 0` right after loading the Q-table in `play.py`.
- The included notebook (`Copy_of_Reinforcement.ipynb`) contains an earlier, exploratory two-player (human vs. human) prototype of the game logic and is not required to run the training/play scripts above.
- The agent only trains as **X**; it has never learned from the **O** perspective, so its knowledge is one-sided (though the board-state Q-table generalizes reasonably well due to how states are stored).
