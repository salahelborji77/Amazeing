*This project has been created as part of the 42 curriculum by elachgar and selborji.*

# A-Maze-ing

## Description

**A-Maze-ing** is a maze generation and visualization project developed as part of the 42 curriculum. The goal is to generate a maze based on configurable parameters, solve it using an algorithm, and display it visually using terminal.

The program:

* Parses a configuration file (`config.txt`)
* Generates a maze using a chosen algorithm
* Solves the maze (BFS)
* Displays the maze and solution using Terminal

This project focuses on algorithm design, data structures, parsing, and clean architecture.

---

##  Instructions

### Requirements

* Python 3.10+

###  Installation

```bash
make install
```

### Run the program

```bash
make run
```

Make sure `config.txt` is present in the root directory.

---

## Config File Structure

The configuration file (`config.txt`) defines how the maze is generated.

### Format:

```
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=14,19
PERFECT=True
OUTPUT_FILE=maze.txt
SEED = 42 #Opional
```

### Parameters:

* `WIDTH`: number of columns
* `HEIGHT`: number of rows
* `ENTRY`: starting point `(row,col)`
* `EXIT`: ending point `(row,col)`
* `PERFECT`: whether the maze has a unique solution
* `OUTPUT_FILE`: file where the maze is saved
* `SEED`: starting point for the random generator

---

## Maze Generation Algorithm

### Algorithm used:

**Depth-First Search (DFS) with backtracking**

### How it works:

* Start from an initial cell
* Randomly visit unvisited neighbors
* Remove walls between current and next cell
* Backtrack when no unvisited neighbors exist

---

## Why this algorithm?

DFS was chosen because:

* It is simple and efficient
* Produces visually appealing mazes
* Guarantees a valid path between entry and exit
* Easy to implement using a stack

---

## Maze Solving

The maze is solved using:

* **Breadth-First Search (BFS)**

This guarantees the shortest path from entry to exit.

---

## Reusable Code

The following parts are reusable:

* **Config parser**  can be reused for any structured config file
* **Grid + direction system**  reusable for pathfinding problems
* **BFS solver**  works for any grid-based shortest path
* **Maze generator (DFS)**  adaptable to other grid systems

---

## Features

* Maze generation (DFS)
* Pathfinding (BFS)
* Graphical display (terminal)
---

## Technical Choices

* Python for rapid development
* Bitmasking for efficient wall representation
* Modular architecture (parser, generator, renderer)

---

## Team & Project Management

### Team Members

* elachgar —  algorithms
* selborji —  parsing
---

### Planning

Initial plan:

* Implement maze generator
* Add solver
* Add visualization
* Add config parsing

Evolution:

* Debugging took longer than expected
* Parser validation improved over time
* Visualization refined after logic was stable

---

### What worked well

* Modular structure
* DFS + BFS combination
* Bitmask wall system

---

### What could be improved

* Better error handling
* More flexible config system
* Support for multiple algorithms

---

### Tools used

* VS Code
* Git & GitHub
* Python debugger
* Poetry 
---

## Use of AI

AI tools were used for:

* Debugging logic errors
* Understanding Python concepts
* Improving code structure
* Writing and refining documentation

All core logic and implementation were written and understood by the developer.

---

## Resources

* DFS & BFS algorithms:

  * https://en.wikipedia.org/wiki/Depth-first_search
  * https://en.wikipedia.org/wiki/Breadth-first_search

* Maze generation:

  * https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking
  * https://docs.python.org/3/

---

## Future Improvements

* Add multiple maze generation algorithms (Dishkistra)
* Add animation for generation
* Improve UI (menus, controls)
* Export maze as image

---

## Conclusion

This project helped strengthen understanding of:

* Data structures
* Clean code practices
* Debugging complex systems

---
