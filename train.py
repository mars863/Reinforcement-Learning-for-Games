"""
==========================================
Train Q-Learning Tic Tac Toe Agent
==========================================

Flow

Create Environment
↓

Create Agent
↓

Play Thousands of Games
↓

Learn From Rewards
↓

Save Q-Table
"""

import pickle
import random

from environment import Env
from agent import QLearningAgent


# -----------------------------------------
# Create Environment
# -----------------------------------------

env = Env()

# -----------------------------------------
# Create Agent
# -----------------------------------------

agent = QLearningAgent()

# -----------------------------------------
# Number of Games
# -----------------------------------------

episodes = 50000

# -----------------------------------------
# Start Training
# -----------------------------------------

for episode in range(episodes):

    # Start New Game

    env.reset()

    done = False

    current_symbol = "X"

    while not done:

        # -----------------------------
        # Current State
        # -----------------------------

        state = env.get_state(current_symbol)

        # -----------------------------
        # Empty Positions
        # -----------------------------

        actions = env.available_actions()

        # -----------------------------
        # Agent Chooses Move
        # -----------------------------

        if current_symbol == "X":
            action = agent.choose_action(
                state,
                actions
            )
        else:
            action = random.choice(actions)

        # -----------------------------
        # Environment Executes Move
        # -----------------------------

        next_state, reward, done = env.step(
            action,
            current_symbol
        )

        # -----------------------------
        # Learn
        # -----------------------------

        if current_symbol == "X":
            agent.update_q_value(
                state,
                action,
                reward,
                env.get_state("O" if not done else current_symbol),
                done
            )

        # -----------------------------
        # Change Player
        # -----------------------------

        if current_symbol == "X":
            current_symbol = "O"
        else:
            current_symbol = "X"

    # -------------------------------------
    # Reduce Exploration
    # -------------------------------------

    agent.decay_epsilon()

    # -------------------------------------
    # Show Progress
    # -------------------------------------

    if (episode + 1) % 1000 == 0:

        print(
            f"Episode {episode+1}/{episodes} "
            f"Epsilon = {agent.epsilon:.4f}"
        )

# -----------------------------------------
# Save Learned Q-Table
# -----------------------------------------

with open("q_table.pkl", "wb") as file:

    pickle.dump(agent.q_table, file)

print()

print("================================")

print("Training Completed Successfully")

print("Q-Table Saved as q_table.pkl")

print("================================")