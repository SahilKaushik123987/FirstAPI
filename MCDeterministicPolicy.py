import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import math

#Problem Instance
nSteps = 50
nStates = 2
nActions = 3
states = [0,1]
actions = [0,1,2]
gamma = 0.9
nEpisodes = 100
tr_matrix = np.array([[[0.3, 0.7], [0.8, 0.2], [0.6, 0.4]], [[0.9, 0.1], [0.25, 0.75], [0.5, 0.5]]])
reward_matrix = np.array([[[2, 3], [1, 3], [2, 2]], [[1, 2], [4, 3], [1, 1]]])
policy = np.array([0,2])  #test_policy


class experience:
    def __init__(self, nSteps, nStates, nActions, states, actions, gamma, tr_matrix, reward_matrix, policy):
        self.nActions = nActions
        self.nSteps = nSteps
        self.nStates = nStates
        self.states = states
        self.actions = actions
        self.gamma = gamma
        self.tr_matrix = tr_matrix
        self.reward_matrix = reward_matrix
        self.policy = policy

    def take_action(self, policy, current_state):
        action = policy[current_state]
        next_state = self.random_choice(self.tr_matrix_matrix[current_state, action, :])
        reward = self.reward_matrix[current_state, action, next_state]
        return next_state, reward
    
    def random_choice(self, input_vector)
        dummy_rand = np.random.uniform(0,1)
        cumul_vector = np.zeros(len(input_vector))
        #normalize
        total = np.
