"""
main.py

Main execution entry for the Neural Compiler.
"""

import time

from evolution.evolution_engine import EvolutionEngine
from visualization.dashboard import Dashboard


def build_safe_vm_state(best):

    safe_code = (
        best.code.copy()
        if best.code
        else []
    )

    # Ensure minimum RAM size
    while len(safe_code) < 128:
        safe_code.append(0)

    return {
        "registers": {
            "A": safe_code[0],
            "B": safe_code[1],
            "C": safe_code[2],
            "D": safe_code[3],
        },
        "memory": safe_code[:128]
    }


def main():

    print("\n===================================")
    print(" NEURAL COMPILER INITIALIZING ")
    print("===================================\n")

    engine = EvolutionEngine(
        population_size=50,
        genome_size=64
    )

    dashboard = Dashboard()

    generations = 1000

    try:

        for generation in range(generations):

            # ----------------------------------------
            # EVALUATE POPULATION
            # ----------------------------------------

            engine.evaluate_population()

            best = engine.population.best()

            vm_state = build_safe_vm_state(best)

            fault_message = None

            if not best.valid:
                fault_message = (
                    "Invalid genome execution"
                )

            dashboard.update(
                vm_state=vm_state,
                fitness=best.fitness,
                faults=fault_message
            )

            # ----------------------------------------
            # DISPLAY
            # ----------------------------------------

            print(
                f"\n=========== "
                f"GENERATION {generation} "
                f"===========\n"
            )

            dashboard.display()

            print(
                f"\nBEST FITNESS: "
                f"{best.fitness}"
            )

            print(
                f"EXECUTION TIME: "
                f"{best.execution_time:.4f} ms"
            )

            print(
                f"VALID: "
                f"{best.valid}"
            )

            # ----------------------------------------
            # EVOLVE
            # ----------------------------------------

            engine.next_generation()

            time.sleep(0.2)

    except KeyboardInterrupt:

        print("\n\nEvolution stopped manually.")

    except Exception as e:

        print("\n[FATAL ERROR]")
        print(str(e))


if __name__ == "__main__":

    main()