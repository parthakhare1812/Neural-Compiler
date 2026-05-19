"""
ram_renderer.py

Renders VM memory in a matrix-style layout.
"""

class RAMRenderer:

    def __init__(self):

        self.memory = []

    # ---------------------------------------------------
    # LOAD MEMORY
    # ---------------------------------------------------

    def render(self, memory):

        self.memory = memory

    # ---------------------------------------------------
    # DISPLAY
    # ---------------------------------------------------

    def display(self):

        print("\n--- RAM STATE ---")

        if not self.memory:

            print("Empty memory.")

            return

        for i in range(0, len(self.memory), 16):

            row = self.memory[i:i+16]

            formatted = " ".join(
                f"{byte:02X}"
                for byte in row
            )

            print(
                f"{i:04X} | {formatted}"
            )