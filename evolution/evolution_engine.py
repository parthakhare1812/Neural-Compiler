"""
evolution_engine.py

Main evolutionary engine.
"""

from evolution.population import Population
from evolution.selector import Selector
from evolution.crossover import Crossover
from evolution.mutator import Mutator
from evolution.fitness import FitnessEvaluator


class EvolutionEngine:

    def __init__(
        self,
        population_size=100,
        genome_size=64
    ):

        self.population = Population(
            size=population_size,
            genome_size=genome_size
        )

        self.fitness = FitnessEvaluator()

    # ---------------------------------------------------
    # EVALUATE POPULATION
    # ---------------------------------------------------

    def evaluate_population(self):

        for genome in self.population.genomes:

            try:

                self.fitness.evaluate(genome)

            except Exception as e:

                genome.fitness = -9999

                genome.valid = False

                print(
                    "[Evaluation Error]",
                    str(e)
                )

    # ---------------------------------------------------
    # ELITE SELECTION
    # ---------------------------------------------------

    def get_elites(self, count=10):

        self.population.sort()

        return self.population.genomes[:count]

    # ---------------------------------------------------
    # NEXT GENERATION
    # ---------------------------------------------------

    def next_generation(self):

        self.population.sort()

        elites = self.get_elites(10)

        new_genomes = []

        # ----------------------------------------
        # PRESERVE ELITES
        # ----------------------------------------

        for elite in elites:

            cloned = elite.clone()

            cloned.age += 1

            new_genomes.append(cloned)

        # ----------------------------------------
        # GENERATE CHILDREN
        # ----------------------------------------

        while len(new_genomes) < self.population.size:

            try:

                parent1 = Selector.tournament(
                    self.population
                )

                parent2 = Selector.tournament(
                    self.population
                )

                child = Crossover.uniform(
                    parent1,
                    parent2
                )

                # ------------------------------
                # MUTATION
                # ------------------------------

                child.code = Mutator.mutate(
                    child.code
                )

                child.generation = (
                    self.population.generation + 1
                )

                new_genomes.append(child)

            except Exception as e:

                print(
                    "[Generation Error]",
                    str(e)
                )

        self.population.genomes = new_genomes

        self.population.generation += 1

    # ---------------------------------------------------
    # TRAIN
    # ---------------------------------------------------

    def evolve(self, generations=100):

        for generation in range(generations):

            self.evaluate_population()

            best = self.population.best()

            print(
                f"[Generation {generation}] "
                f"Fitness={best.fitness} "
                f"Execution={best.execution_time:.4f}ms "
                f"Valid={best.valid}"
            )

            self.next_generation()