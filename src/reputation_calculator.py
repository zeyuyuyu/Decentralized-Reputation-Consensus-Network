import math

class ReputationCalculator:
    def __init__(self, transaction_history):
        self.transaction_history = transaction_history

    def calculate_reputation(self, user_id):
        total_transactions = len(self.transaction_history)
        user_transactions = [tx for tx in self.transaction_history if tx['user_id'] == user_id]
        user_transaction_count = len(user_transactions)

        if total_transactions == 0:
            return 0.5

        weight = user_transaction_count / total_transactions
        reputation_score = 0

        for tx in user_transactions:
            reputation_score += tx['amount'] * tx['rating']

        return reputation_score * weight
