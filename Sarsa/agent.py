import random
import numpy as np

class SARSAAgent:
    def __init__(self, max_inventory, actions, alpha=0.1, gamma=0.9, epsilon=0.1):
        self.max_inventory = max_inventory
        self.actions = actions
        self.alpha = alpha          # learning rate
        self.gamma = gamma          # discount factor
        self.epsilon = epsilon      # exploration rate
        self.q_table = {}           # stores Q-values for (state, action)

    def get_q(self, state, action):
        """Return the Q-value for a state-action pair."""
        return self.q_table.get((state, action), 0.0)

    def choose_action(self, state):
        """Choose an action using ε-greedy strategy."""
        if random.random() < self.epsilon:
            return random.choice(self.actions)
        q_values = [self.get_q(state, a) for a in self.actions]
        return self.actions[int(np.argmax(q_values))]

    def update(self, state, action, reward, next_state, next_action):
        """Perform SARSA update."""
        current_q = self.get_q(state, action)
        next_q = self.get_q(next_state, next_action)
        td_target = reward + self.gamma * next_q
        new_q = current_q + self.alpha * (td_target - current_q)
        self.q_table[(state, action)] = new_q

    def reset(self):
        """Reset Q-table (optional helper)."""
        self.q_table = {}
