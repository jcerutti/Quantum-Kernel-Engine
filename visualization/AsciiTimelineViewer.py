# visualization/AsciiTimelineViewer.py
import time
import os

class AsciiTimelineViewer:
    """
    Real-time ASCII Gantt chart for quantum jobs.
    Shows:
    - Gate execution
    - Measurement
    - Feedback
    - Error correction
    - Live state updates
    """

    def __init__(self, step_delay_ms=300):
        self.step_delay = step_delay_ms / 1000  # convert to seconds
        self.time_cursor = 0  # total simulated time
        self.rows = {
            "Gate": [],
            "EC": [],
            "FB": [],
            "LS": []
        }

    def update(self, step_name, gate=False, ec=False, fb=False, ls=True):
        """
        Add one step to the timeline and render
        """
        # Add markers to each row
        for row in self.rows:
            marker = ""
            if row == "Gate" and gate:
                marker = step_name
            elif row == "EC" and ec:
                marker = "EC"
            elif row == "FB" and fb:
                marker = "FB"
            elif row == "LS" and ls:
                marker = "LS"
            else:
                marker = "   "  # empty space

            self.rows[row].append(marker)

        self.render()
        time.sleep(self.step_delay)
        self.time_cursor += self.step_delay

    def render(self):
        # Clear terminal
        os.system("cls" if os.name == "nt" else "clear")

        print(f"Time (s) → {self.time_cursor:.2f}\n")
        for row, timeline in self.rows.items():
            line = row + " : "
            for marker in timeline:
                line += f"{marker:5}"  # fixed width for alignment
            print(line)
        print("\nLegend: Gate = gate name, EC = error correction, FB = feedback, LS = live state")
