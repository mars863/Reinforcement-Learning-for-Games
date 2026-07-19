"""
=====================================
Play Against Trained AI
=====================================
"""

import pickle

from environment import Env
from agent import QLearningAgent


# ---------------------------------
# Create Environment
# ---------------------------------

env = Env()

# ---------------------------------
# Create Agent
# ---------------------------------

agent = QLearningAgent()

# ---------------------------------
# Load Trained Q Table
# ---------------------------------

with open("q_table.pkl", "rb") as file:

    agent.q_table = pickle.load(file)

print("Q Table Loaded Successfully!")

print()

# ---------------------------------
# Start Game
# ---------------------------------

env.reset()

done = False

while not done:

    # -----------------------------
    # Show Board
    # -----------------------------

    env.display()

    # -----------------------------
    # Human Turn
    # -----------------------------

    while True:

        action = int(input("Enter Position (1-9): "))

        if action not in env.available_actions():

            print("Invalid Move")

        else:

            break

    next_state, reward, done = env.step(
        action,
        "X"
    )

    # -----------------------------
    # Human Won
    # -----------------------------

    if done:

        env.display()

        if reward == 1:

            print("You Win!")

        else:

            print("Draw")

        break

    # -----------------------------
    # AI Turn
    # -----------------------------

    state = env.get_state("O")

    actions = env.available_actions()

    action = agent.choose_action(
        state,
        actions
    )

    print()

    print("AI Chose :", action)

    next_state, reward, done = env.step(
        action,
        "O"
    )

    # -----------------------------
    # AI Won
    # -----------------------------

    if done:

        env.display()

        if reward == 1:

            print("AI Wins!")

        else:

            print("Draw")

        break