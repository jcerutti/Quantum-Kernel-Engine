import math

class PulseSimulator:

    def generate(self, gate):
        if gate == "H":
            return {"amp": 0.5, "phase": math.pi / 2, "duration": 20}
        if gate == "X":
            return {"amp": 1.0, "phase": 0, "duration": 10}
        if gate == "CX":
            return {"amp": 1.2, "phase": math.pi, "duration": 40}

        raise ValueError("Unknown gate")

    def apply(self, pulse):
        # Simulated hardware response
        return f"pulse({pulse}) applied"
