import numpy as np
import os
import time

class LiveStateViewer:

    def render(self, qpu):
        print("\n" + "-" * 40)

        if hasattr(qpu, "state"):
            self._render_statevector(qpu.state)

        elif hasattr(qpu, "rho"):
            self._render_density(qpu.rho)

    def _render_statevector(self, state):
        print("Live State Vector:\n")
        for i, amp in enumerate(state):
            prob = abs(amp) ** 2
            if prob > 1e-4:
                print(f"|{format(i, 'b')}>  amp={amp:.3f}  prob={prob:.3f}")

    def _render_density(self, rho):
        print("Live Density Matrix (diag):\n")
        probs = np.real(np.diag(rho))
        for i, p in enumerate(probs):
            if p > 1e-4:
                print(f"|{format(i, 'b')}>  prob={p:.3f}")
