class SimPulseBackend(PulseBackend):
    def play(self, pulse, qubit):
        print(f"[SIM Pulse] {pulse} on q{qubit}")
