import numpy as np

class ErrorCorrection:

    def __init__(self, threshold):
        self.threshold = threshold

    def check_and_correct(self, qpu):
        if not hasattr(qpu, "rho"):
            return

        purity = np.real(np.trace(qpu.rho @ qpu.rho))

        if purity < (1 - self.threshold):
            self._renormalize(qpu)

    def _renormalize(self, qpu):
        trace = np.trace(qpu.rho)
        qpu.rho = qpu.rho / trace
