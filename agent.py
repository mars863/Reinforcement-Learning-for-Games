import random


class QLearningAgent:

    def __init__(self):
        """
        Constructor

        q_table : Stores all learned knowledge

        alpha   : Learning Rate
        gamma   : Discount Factor
        epsilon : Exploration Rate
        """

        self.q_table = {}

        self.alpha = 0.1

        self.gamma = 0.9

        self.epsilon = 1.0

        self.epsilon_decay = 0.995

        self.min_epsilon = 0.01

    # -----------------------------------------------------

    def get_q_values(self, state):
        """
        Returns Q-values for a state.

        If state is new,
        initialize all 9 moves with 0.
        """

        if state not in self.q_table:

            self.q_table[state] = [
                0,0,0,
                0,0,0,
                0,0,0
            ]

        return self.q_table[state]

    # -----------------------------------------------------

    def choose_action(self, state, available_actions):
        """
        Chooses action using
        epsilon-greedy policy.
        """

        q_values = self.get_q_values(state)

        if not available_actions:
            return None

        # -------------------------
        # Exploration
        # -------------------------

        if random.random() < self.epsilon:

            action = random.choice(available_actions)

            return action

        # -------------------------
        # Exploitation
        # -------------------------

        best_action = available_actions[0]

        best_value = q_values[best_action-1]

        for action in available_actions:

            if q_values[action-1] > best_value:

                best_value = q_values[action-1]

                best_action = action

        return best_action

    # -----------------------------------------------------

    def update_q_value(
            self,
            state,
            action,
            reward,
            next_state,
            done
    ):
        """
        Updates Q-table
        using Q-Learning Equation.
        """

        current_q = self.get_q_values(state)[action-1]

        if done:

            target = reward

        else:

            next_q = max(self.get_q_values(next_state))

            target = reward + self.gamma * next_q

        new_q = current_q + self.alpha * (target-current_q)

        self.q_table[state][action-1] = new_q

    # -----------------------------------------------------

    def decay_epsilon(self):
        """
        Reduces exploration slowly.
        """

        if self.epsilon > self.min_epsilon:

            self.epsilon *= self.epsilon_decay

            if self.epsilon < self.min_epsilon:

                self.epsilon = self.min_epsilon