from datetime import datetime, timedelta
import math

class ReputationCalculator:
    def __init__(self):
        self.decay_factor = 0.1  # Controls how quickly old contributions decay
        self.max_age_days = 365  # Max age to consider for contributions

    def calculate_reputation_score(self, contributions, validations):
        """Calculate a user's reputation score based on their contributions and validations.
        
        Args:
            contributions (list): List of dictionaries containing contribution data
                Each dict should have: {'timestamp': datetime, 'impact_score': float}
            validations (list): List of dictionaries containing validation data
                Each dict should have: {'timestamp': datetime, 'weight': float}
                
        Returns:
            float: Calculated reputation score
        """
        now = datetime.now()
        score = 0.0

        # Process contributions
        for contribution in contributions:
            age = (now - contribution['timestamp']).days
            if age <= self.max_age_days:
                time_decay = math.exp(-self.decay_factor * age/365)
                score += contribution['impact_score'] * time_decay

        # Process validations from other network participants
        validation_weight = 0.0
        for validation in validations:
            age = (now - validation['timestamp']).days
            if age <= self.max_age_days:
                time_decay = math.exp(-self.decay_factor * age/365)
                validation_weight += validation['weight'] * time_decay

        # Combine raw score with validation weight
        final_score = score * (1 + math.log1p(validation_weight))

        return max(0, final_score)

    def get_percentile_rank(self, user_score, all_scores):
        """Calculate the percentile rank of a user's reputation score.
        
        Args:
            user_score (float): The reputation score to rank
            all_scores (list): List of all reputation scores in the network
            
        Returns:
            float: Percentile rank (0-100)
        """
        if not all_scores:
            return 0.0
            
        below = sum(1 for score in all_scores if score < user_score)
        return (below / len(all_scores)) * 100

    def calculate_confidence(self, num_validations, time_span_days):
        """Calculate confidence level in a reputation score.
        
        Args:
            num_validations (int): Number of validations received
            time_span_days (int): Time span of activity in days
            
        Returns:
            float: Confidence score (0-1)
        """
        # More validations and longer history increase confidence
        validation_factor = math.log1p(num_validations) / 5  # Diminishing returns
        time_factor = min(time_span_days / 365, 1)  # Cap at 1 year
        
        confidence = (validation_factor + time_factor) / 2
        return min(max(confidence, 0), 1)  # Clamp between 0-1