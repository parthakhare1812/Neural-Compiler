"""
population.py

Population manager for genomes.
"""

from evolution.genome import Genome


class Population:

    def __init__(
        self,
        size=100,
        genome_size=64
    ):

        self.size = size

        self.genomes = [
            Genome(size=genome_size)
            for _ in range(size)
        ]

        self.generation = 0

    # ---------------------------------------------------
    # SORT
    # ---------------------------------------------------

    def sort(self):

        self.genomes.sort(
            key=lambda g: g.fitness,
            reverse=True
        )

    # ---------------------------------------------------
    # BEST
    # ---------------------------------------------------

    def best(self):

        self.sort()

        return self.genomes[0]

    # ---------------------------------------------------
    # AVERAGE FITNESS
    # ---------------------------------------------------

    def average_fitness(self):

        total = sum(
            g.fitness
            for g in self.genomes
        )

        return total / len(self.genomes)

    # ---------------------------------------------------
    # TOP N
    # ---------------------------------------------------

    def top_n(self, n=10):

        self.sort()

        return self.genomes[:n]