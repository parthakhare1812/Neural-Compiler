"""
register_panel.py

Displays CPU register states.
"""

class RegisterPanel:

    def __init__(self):

        self.registers = {}

    # ---------------------------------------------------
    # UPDATE REGISTERS
    # ---------------------------------------------------

    def render(self, registers):

        self.registers = registers

    # ---------------------------------------------------
    # DISPLAY
    # ---------------------------------------------------

    def display(self):

        print("\n--- REGISTERS ---")

        if not self.registers:

            print("No registers loaded.")

            return

        for reg, value in self.registers.items():

            print(
                f"{reg} : "
                f"{value:02X} ({value})"
            )