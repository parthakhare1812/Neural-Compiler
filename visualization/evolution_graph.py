"""
evolution_graph.py

Tracks fitness evolution over generations.
"""

class EvolutionGraph:

    def __init__(self):

        self.history = []

    # ---------------------------------------------------
    # ADD FITNESS POINT
    # ---------------------------------------------------

    def add_point(self, fitness):

        self.history.append(fitness)

        if len(self.history) > 50:
            self.history.pop(0)

    # ---------------------------------------------------
    # DISPLAY GRAPH
    # ---------------------------------------------------

    def display(self):

        print("\n--- Evolution Graph ---")

        if not self.history:
            print("No data.")
            return

        max_fit = max(self.history)

        if max_fit == 0:
            max_fit = 1

        for fitness in self.history:

            bar = int(
                (fitness / max_fit) * 50
            )

            print(
                f"{fitness:6} | "
                + "#" * bar
            )