# agents/shortlist_agent.py

import logging

class ShortlistingAgent:
    def __init__(self, threshold=70):
        """
        Initialize the ShortlistingAgent.

        Args:
            threshold (int): Minimum match score (%) required to be shortlisted.
        """
        self.threshold = threshold

    def is_shortlisted(self, match_score: float) -> bool:
        """
        Determines if a candidate is shortlisted based on match score.

        Args:
            match_score (float): The candidate's overall match score (0–100).

        Returns:
            bool: True if the candidate is shortlisted, False otherwise.
        """
        return match_score >= self.threshold
