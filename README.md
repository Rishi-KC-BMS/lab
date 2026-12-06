<div align="center">

# Computer Science Lab Repository

**BMS College of Engineering | Academic Laboratory Programs**

A structured collection of laboratory programs, pseudocode, and algorithm implementations for practical learning and revision.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Artificial Intelligence](https://img.shields.io/badge/Artificial%20Intelligence-Lab-6366F1?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-05-0F766E?style=for-the-badge)

[Browse Programs](#laboratory-index) · [Getting Started](#getting-started) · [Repository Structure](#repository-structure)

</div>

---

## Overview

This repository serves as a centralized reference for academic laboratory programs. The current collection focuses on Artificial Intelligence, covering intelligent agents, search strategies, optimization, game playing, knowledge representation, and logical inference.

The programs are written in Python and include pseudocode to help connect theoretical concepts with their practical implementations. Sample outputs are included where available.

## Laboratory Index

| Semester | Subject | Language | Programs | Directory |
| :---: | :--- | :---: | :---: | :---: |
| V | [Artificial Intelligence](#semester-v--artificial-intelligence) | Python | 11 | [Browse Files](./AI%205th%20Sem/) |

## Semester V — Artificial Intelligence

[Open Lab Directory](./AI%205th%20Sem/)

**Quick Navigation:** [Agents](#intelligent-agents) · [Search](#search-algorithms) · [Optimization](#local-search-and-optimization) · [Games](#game-playing) · [Logic](#knowledge-representation-and-reasoning)

### Intelligent Agents

| Program | Description | Source Code |
| :--- | :--- | :---: |
| Vacuum Cleaner Agent | Simple reflex and goal-based agents operating in a two-room environment. | [View Code](./AI%205th%20Sem/Vaccum_Cleaner.py) |

### Search Algorithms

| Program | Description | Source Code |
| :--- | :--- | :---: |
| 8-Puzzle — DFS & IDS | Solves the 8-puzzle using Depth-First Search and Iterative Deepening Search. | [View Code](./AI%205th%20Sem/8_Puzzle_DFS_IDS.py) |
| A* Search | Heuristic search for the 8-puzzle using Manhattan distance and misplaced tiles. | [View Code](./AI%205th%20Sem/A_Star_Manhattan_Misplaced.py) |

### Local Search and Optimization

| Program | Description | Source Code |
| :--- | :--- | :---: |
| Hill Climbing — N-Queens | Minimizes conflicts between queens through local search, demonstrated with four queens. | [View Code](./AI%205th%20Sem/Hill_Climb_8_Queens.py) |
| Simulated Annealing | Solves the 8-Queens problem using probabilistic moves and a cooling schedule. | [View Code](./AI%205th%20Sem/Simulated_Annealing.py) |

### Game Playing

| Program | Description | Source Code |
| :--- | :--- | :---: |
| Tic-Tac-Toe | Interactive human-versus-computer game with move selection and win detection. | [View Code](./AI%205th%20Sem/Tic_Tac_Toe.py) |
| Alpha-Beta Pruning | Demonstrates minimax search with alpha-beta pruning on a game tree. | [View Code](./AI%205th%20Sem/Alpha_Beta_Pruning.py) |

### Knowledge Representation and Reasoning

| Program | Description | Source Code |
| :--- | :--- | :---: |
| Propositional Logic | Evaluates logical statements and checks entailment using truth tables. | [View Code](./AI%205th%20Sem/Propositional_Logic.py) |
| First-Order Logic | Demonstrates unification and variable substitution. | [View Code](./AI%205th%20Sem/First_Order_Logic.py) |
| Forward Reasoning | Uses forward chaining to derive conclusions from known facts and rules. | [View Code](./AI%205th%20Sem/Forward_Reasoning.py) |
| FOL Resolution | Demonstrates resolution-based inference in first-order logic. | [View Code](./AI%205th%20Sem/FOL_Resolution.py) |

[Back to Laboratory Index](#laboratory-index)

---

## Repository Structure

```text
lab/
├── AI 5th Sem/
│   ├── 8_Puzzle_DFS_IDS.py
│   ├── A_Star_Manhattan_Misplaced.py
│   ├── Alpha_Beta_Pruning.py
│   ├── FOL_Resolution.py
│   ├── First_Order_Logic.py
│   ├── Forward_Reasoning.py
│   ├── Hill_Climb_8_Queens.py
│   ├── Propositional_Logic.py
│   ├── Simulated_Annealing.py
│   ├── Tic_Tac_Toe.py
│   └── Vaccum_Cleaner.py
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.x
- Git (to clone the repository)
- A code editor such as Visual Studio Code (optional)

The current Python scripts use only the Python standard library; no additional packages are required.

### Clone the Repository

```bash
git clone https://github.com/Rishi-KC-BMS/lab.git
cd lab
```

### Run a Program

Navigate to the relevant laboratory directory:

```bash
cd "AI 5th Sem"
```

Execute the desired Python program:

```bash
python 8_Puzzle_DFS_IDS.py
```

Use `python3` instead if required by your system. On Windows, `py -3` is another option. Some programs may prompt for input during execution.

## Using This Repository

- **Laboratory preparation:** Review the pseudocode before running the implementation.
- **Practical examinations:** Practice the programs and understand the underlying algorithms.
- **Viva preparation:** Study the logic, search strategies, and reasoning techniques.
- **Self-learning:** Modify inputs and observe how the algorithms behave.

---

<div align="center">

**Maintained by [Rishi KC](https://github.com/Rishi-KC-BMS)**

BMS College of Engineering

*For academic learning and reference.*

[Back to Top](#computer-science-lab-repository)

</div>
