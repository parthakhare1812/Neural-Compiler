"""
selector.py

Selection strategies.
"""

import random


class Selector:

    # ---------------------------------------------------
    # TOURNAMENT
    # ---------------------------------------------------

    @staticmethod
    def tournament(population, k=5):

        competitors = random.sample(
            population.genomes,
            k
        )

        competitors.sort(
            key=lambda g: g.fitness,
            reverse=True
        )

        return competitors[0]

    # ---------------------------------------------------
    # ROULETTE
    # ---------------------------------------------------

    @staticmethod
    def roulette(population):

        total_fitness = sum(
            max(g.fitness, 0)
            for g in population.genomes
        )

        if total_fitness == 0:
            return random.choice(
                population.genomes
            )

        pick = random.uniform(
            0,
            total_fitness
        )

        current = 0

        for genome in population.genomes:

            current += max(genome.fitness, 0)

            if current > pick:
                return genome

        return population.genomes[-1]