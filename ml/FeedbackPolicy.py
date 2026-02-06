# ml/FeedbackPolicy.py
from ml.BasePolicy import BasePolicy

class FeedbackPolicy(BasePolicy):
    def decide(self, measurement_bit):
        """
        Decide whether to apply feedback gate
        """
        return measurement_bit == 1
