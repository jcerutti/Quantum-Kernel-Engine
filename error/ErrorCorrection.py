import numpy as np

class ErrorCorrection:
    def __init__(self, threshold, policy=None):
        self.threshold = threshold
        self.policy = policy

    def check_and_correct(self, qpu):
        error_state = self._estimate_error(qpu)

        if self.policy:
            if self.policy.decide(error_state):
                self._apply_correction(qpu)
        else:
            if error_state > self.threshold:
                self._apply_correction(qpu)

    def _estimate_error(self, qpu):
        # hardware real puede sobrescribir estimate_error()
        if hasattr(qpu, "estimate_error"):
            return qpu.estimate_error()

        # simulador density-matrix
        if hasattr(qpu, "rho"):
            purity = np.real(np.trace(qpu.rho @ qpu.rho))
            return 1.0 - purity

        return 0.0

    def _apply_correction(self, qpu):
        if hasattr(qpu, "apply_correction"):
            qpu.apply_correction()
        elif hasattr(qpu, "rho"):
            trace = np.trace(qpu.rho)
            if trace != 0:
                qpu.rho = qpu.rho / trace
