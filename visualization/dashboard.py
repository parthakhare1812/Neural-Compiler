"""
dashboard.py

Main visualization dashboard controller.
"""

from visualization.ram_renderer import RAMRenderer
from visualization.register_panel import RegisterPanel
from visualization.evolution_graph import EvolutionGraph
from visualization.fault_visualizer import FaultVisualizer


class Dashboard:

    def __init__(self):

        self.ram_renderer = RAMRenderer()

        self.register_panel = RegisterPanel()

        self.evolution_graph = EvolutionGraph()

        self.fault_visualizer = FaultVisualizer()

    # ---------------------------------------------------
    # UPDATE DASHBOARD
    # ---------------------------------------------------

    def update(
        self,
        vm_state,
        fitness,
        faults=None
    ):

        self.ram_renderer.render(
            vm_state["memory"]
        )

        self.register_panel.render(
            vm_state["registers"]
        )

        self.evolution_graph.add_point(
            fitness
        )

        if faults:

            self.fault_visualizer.add_fault(
                faults
            )

    # ---------------------------------------------------
    # DISPLAY
    # ---------------------------------------------------

    def display(self):

        print("\n========== DASHBOARD ==========\n")

        self.register_panel.display()

        self.ram_renderer.display()

        self.evolution_graph.display()

        self.fault_visualizer.display()