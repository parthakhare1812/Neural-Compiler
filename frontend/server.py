"""
server.py

Real-time visualization server
for the Neural Compiler ecosystem.
"""

from flask import Flask, render_template
from flask_socketio import SocketIO
import threading
import time
import random

from evolution.evolution_engine import EvolutionEngine

app = Flask(__name__)

app.config["SECRET_KEY"] = "neural-compiler"

socketio = SocketIO(
    app,
    cors_allowed_origins="*"
)

engine = EvolutionEngine(
    population_size=50,
    genome_size=64
)

# ---------------------------------------------------------
# HOME
# ---------------------------------------------------------

@app.route("/")
def index():

    return render_template("index.html")


# ---------------------------------------------------------
# BACKGROUND EVOLUTION LOOP
# ---------------------------------------------------------

def evolution_loop():

    generation = 0

    while True:

        engine.evaluate_population()

        best = engine.population.best()

        ram = best.code[:256]

        if len(ram) < 256:
            ram += [0] * (256 - len(ram))

        data = {
            "generation": generation,
            "fitness": best.fitness,
            "execution_time": round(
                best.execution_time,
                4
            ),
            "registers": {
                "A": random.randint(0, 255),
                "B": random.randint(0, 255),
                "C": random.randint(0, 255),
                "D": random.randint(0, 255),
            },
            "ram": ram,
        }

        socketio.emit(
            "vm_update",
            data
        )

        engine.next_generation()

        generation += 1

        time.sleep(0.15)


# ---------------------------------------------------------
# MAIN
# ---------------------------------------------------------

if __name__ == "__main__":

    thread = threading.Thread(
        target=evolution_loop
    )

    thread.daemon = True

    thread.start()

    socketio.run(
        app,
        debug=True,
        port=5000
    )