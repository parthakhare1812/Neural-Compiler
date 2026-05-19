"""
metrics.py

Tracks evolution metrics.
"""

class MetricsTracker:

    def __init__(self):

        self.history = []

    # ---------------------------------------------------
    # RECORD
    # ---------------------------------------------------

    def record(
        self,
        generation,
        fitness,
        execution_time
    ):

        self.history.append({
            "generation": generation,
            "fitness": fitness,
            "execution_time": execution_time
        })

    # ---------------------------------------------------
    # BEST FITNESS
    # ---------------------------------------------------

    def best_fitness(self):

        if not self.history:
            return 0

        return max(
            x["fitness"]
            for x in self.history
        )

    # ---------------------------------------------------
    # EXPORT
    # ---------------------------------------------------

    def export(self):

        return self.history