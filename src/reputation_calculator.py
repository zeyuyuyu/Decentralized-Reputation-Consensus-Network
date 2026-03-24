import hashlib
import time

class ReputationCalculator:
    def __init__(self, network_size, reputation_decay_rate):
        self.network_size = network_size
        self.reputation_decay_rate = reputation_decay_rate
        self.reputation_scores = [1.0 / network_size] * network_size
        self.transaction_history = []

    def update_reputation(self, sender_index, receiver_index, transaction_value):
        self.transaction_history.append((sender_index, receiver_index, transaction_value))
        self.recalculate_reputation()

    def recalculate_reputation(self):
        new_scores = [0.0] * self.network_size
        for sender_index, receiver_index, transaction_value in self.transaction_history:
            new_scores[receiver_index] += transaction_value * self.reputation_scores[sender_index]
        for i in range(self.network_size):
            new_scores[i] = new_scores[i] / sum(new_scores)
        self.reputation_scores = new_scores

    def get_reputation_score(self, node_index):
        return self.reputation_scores[node_index]

    def hash_reputation_state(self):
        state_str = ''.join(f'{score:.8f}' for score in self.reputation_scores)
        return hashlib.sha256(state_str.encode()).hexdigest()

    def decay_reputation(self):
        for i in range(self.network_size):
            self.reputation_scores[i] *= (1 - self.reputation_decay_rate)
