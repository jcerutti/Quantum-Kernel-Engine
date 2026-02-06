class ClassicalBridge:

    def feedback(self, measurement):
        # Example: if measured 1 on qubit 0 → apply X
        return measurement[0] == "1"
