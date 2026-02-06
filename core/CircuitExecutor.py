# core/CircuitExecutor.py
import time

class CircuitExecutor:
    """
    Executes a quantum job on a given QPU backend, with optional:
    - LiveStateViewer
    - ASCII timeline (AsciiTimelineViewer)
    - Error correction
    - Classical feedback
    """

    def __init__(
        self,
        qpu,
        dispatcher,
        bridge=None,
        viewer=None,
        ec=None,
        exec_cfg=None,
        ascii_viewer=None
    ):
        self.qpu = qpu
        self.dispatcher = dispatcher
        self.bridge = bridge
        self.viewer = viewer
        self.ec = ec
        self.exec_cfg = exec_cfg or {"timing": True, "step_delay_ms": 300}
        self.ascii_viewer = ascii_viewer

    def execute(self, job):
        """
        Execute a quantum job.
        """

        # --- Initialize circuit if backend requires it ---
        if hasattr(self.qpu, "create_circuit"):
            self.qpu.create_circuit(job["qubits"], job["cbits"])

        last_measurement = None

        for step in job["program"]:
            step_type = step["type"]
            gate_name = step.get("name", " ")

            # =====================
            # Gate step
            # =====================
            if step_type == "gate":
                self.dispatcher.dispatch(
                    gate_name=gate_name,
                    targets=step["targets"]
                )

                # Error correction (sim or soft check)
                if self.ec and not self.qpu.is_hardware():
                    self.ec.check_and_correct(self.qpu)

                # Live state visualization
                if self.viewer:
                    self.viewer.render(self.qpu)

                # ASCII timeline update
                if self.ascii_viewer:
                    self.ascii_viewer.update(
                        step_name=gate_name,
                        gate=True,
                        ec=bool(self.ec),
                        fb=False,
                        ls=bool(self.viewer)
                    )

                self._delay()

            # =====================
            # Measurement step
            # =====================
            elif step_type == "measure":
                measurement = self.qpu.run()
                last_measurement = measurement
                fb_applied = False

                # Classical feedback
                if self.bridge and self.bridge.feedback(next(iter(measurement))):
                    self.dispatcher.dispatch("X", [0])
                    fb_applied = True

                # Hardware-safe error detection
                if self.ec and self.qpu.is_hardware():
                    self.ec.check(measurement)

                # Live visualization after collapse
                if self.viewer:
                    self.viewer.render(self.qpu)

                # ASCII timeline update
                if self.ascii_viewer:
                    self.ascii_viewer.update(
                        step_name="M",
                        gate=False,
                        ec=bool(self.ec),
                        fb=fb_applied,
                        ls=bool(self.viewer)
                    )

                self._delay()

        return last_measurement

    # =====================
    # Internal helpers
    # =====================
    def _delay(self):
        if self.exec_cfg.get("timing", True):
            time.sleep(self.exec_cfg["step_delay_ms"] / 1000)
