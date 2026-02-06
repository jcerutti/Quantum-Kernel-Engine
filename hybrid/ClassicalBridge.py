class ClassicalBridge:
    def __init__(self, policy=None):
        self.policy = policy

    def feedback(self, measurement):
        """
        measurement: dict o lista de bits medidos
        """
        if self.policy:
            return self.policy.decide(measurement)

        # comportamiento default (simple y determinista)
        # ejemplo: si qubit 0 mide 1 → feedback True
        if isinstance(measurement, (list, tuple)):
            return measurement[0] == 1
        if isinstance(measurement, dict):
            return measurement.get(0) == 1

        return False
