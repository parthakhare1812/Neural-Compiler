"""
fault_visualizer.py

Tracks execution failures and mutation faults.
"""

from collections import deque


class FaultVisualizer:

    def __init__(self):

        self.faults = deque(maxlen=20)

    # ---------------------------------------------------
    # ADD FAULT
    # ---------------------------------------------------

    def add_fault(self, fault):

        self.faults.appendleft(fault)

    # ---------------------------------------------------
    # DISPLAY FAULTS
    # ---------------------------------------------------

    def display(self):

        print("\n--- Fault Stream ---")

        if not self.faults:

            print("No faults detected.")

            return

        for fault in self.faults:

            print(f"[FAULT] {fault}")