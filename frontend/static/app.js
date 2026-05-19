const socket = io();

const ramGrid = document.getElementById("ram-grid");

const generation = document.getElementById("generation");
const fitness = document.getElementById("fitness");
const execTime = document.getElementById("exec-time");

const regA = document.getElementById("regA");
const regB = document.getElementById("regB");
const regC = document.getElementById("regC");
const regD = document.getElementById("regD");

let ramCells = [];

// -----------------------------------------------------
// CREATE RAM GRID
// -----------------------------------------------------

for(let i = 0; i < 256; i++){

    const cell = document.createElement("div");

    cell.classList.add("cell");

    cell.innerText = "00";

    ramGrid.appendChild(cell);

    ramCells.push(cell);
}

// -----------------------------------------------------
// SOCKET UPDATE
// -----------------------------------------------------

socket.on("vm_update", (data) => {

    generation.innerText = data.generation;

    fitness.innerText = data.fitness;

    execTime.innerText =
        data.execution_time + " ms";

    regA.innerText = data.registers.A;
    regB.innerText = data.registers.B;
    regC.innerText = data.registers.C;
    regD.innerText = data.registers.D;

    // -----------------------------------------
    // UPDATE RAM
    // -----------------------------------------

    for(let i = 0; i < 256; i++){

        let value = data.ram[i];

        if(value === undefined)
            value = 0;

        ramCells[i].innerText =
            value.toString(16)
                 .toUpperCase()
                 .padStart(2, "0");

        ramCells[i].classList.remove(
            "active"
        );

        ramCells[i].classList.remove(
            "invalid"
        );

        if(value > 0){

            ramCells[i].classList.add(
                "active"
            );
        }

        if(value > 240){

            ramCells[i].classList.add(
                "invalid"
            );
        }
    }
});