# ml/ErrorMitigationModel.py
from ml.BasePolicy import BasePolicy

class ErrorMitigationModel(BasePolicy):
    def decide(self, error_state):
        """
        Returns True if correction should be applied
        """
        return error_state > 0.1
