# ml/BasePolicy.py
class BasePolicy:
    """
    Base interface for ML / heuristic policies.
    Kernel and executor are agnostic to implementation details.
    """

    def decide(self, context):
        raise NotImplementedError("ML policy must implement decide()")
