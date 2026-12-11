# ⚙️ Load Balancing in Parallel Computing Systems

### 👩‍💻 Author: **Sajani G**
### 🎓 Academic Project | Python Simulation

---

## 🧠 Project Overview

This project simulates **load balancing in parallel computing systems**, where multiple processors share workloads to achieve efficient execution and minimize performance bottlenecks.

The simulation demonstrates three classical **load balancing algorithms**:

1. 🟦 **First-Fit**
2. 🟨 **Best-Fit**
3. 🟩 **Worst-Fit**

Each algorithm distributes a set of tasks (each with a workload value) across multiple processors and compares their efficiency using a graphical analysis.

---

## 🎯 **Aim**

To simulate and compare the performance of First-Fit, Best-Fit, and Worst-Fit load balancing algorithms in parallel computing systems using Python.

---

## 🧩 **Project Description**

Load balancing ensures that all processors in a system are utilized efficiently by distributing workloads evenly.  
When one processor is overloaded while others are idle, system performance degrades.  
This project demonstrates how different load balancing algorithms manage this challenge.

### ⚙️ Simulation Process
- A list of tasks with specific workload values is defined.
- Multiple processors (e.g., 3 processors) are available.
- Each algorithm assigns tasks differently to achieve balanced processor loads.
- The final load on each processor is calculated and visualized using **Matplotlib**.

---

## 🧮 **Algorithms Implemented**

Every processor has a fixed **capacity** (default **40**). A task that fits on no processor is marked **rejected**.

### 🔹 1. First-Fit Algorithm
- Scans the processors in order (P1, P2, P3, ...).
- Assigns the task to the **first** processor that has enough remaining capacity.
- Simple and fast, but tends to fill the early processors first.

### 🔹 2. Best-Fit Algorithm
- Considers only processors with enough remaining capacity for the task.
- Chooses the one that will have the **least remaining capacity after** placing the task (the tightest fit).
- Packs processors densely and leaves larger gaps free for big tasks.

### 🔹 3. Worst-Fit Algorithm
- Considers only processors with enough remaining capacity for the task.
- Chooses the one with the **most remaining capacity**.
- Spreads tasks widely, but can leave no processor with room for a large task later.

---

## 💻 **Implementation**

### 🐍 Language & Tools
- **Python 3.11+**
- **Matplotlib** library (for graph visualization)

### 🧠 Code Structure
load_balancing_simulation.py
│
├── first_fit() → Implements the First-Fit algorithm
├── best_fit() → Implements the Best-Fit algorithm
├── worst_fit() → Implements the Worst-Fit algorithm
└── simulate_load_balancing() → Executes and visualizes results

---

## ▶️ **How to Run**

```bash
pip install -r requirements.txt
python load_balancing_simulation.py
```

The single-algorithm scripts can be run the same way, e.g. `python load_balancing_first_fit.py`.

---

## 📤 **Sample Output**

Output of `python load_balancing_simulation.py` (tasks = [20, 10, 5, 15, 25, 5, 30], 3 processors, capacity 40), followed by a grouped bar chart with a dashed line at the capacity:

```text
=====================================
LOAD BALANCING SIMULATION
=====================================
Tasks: [20, 10, 5, 15, 25, 5, 30]
Number of Processors: 3
Capacity per Processor: 40

First-Fit assignments:
  Task 1 (load=20) -> P1
  Task 2 (load=10) -> P1
  Task 3 (load=5) -> P1
  Task 4 (load=15) -> P2
  Task 5 (load=25) -> P2
  Task 6 (load=5) -> P1
  Task 7 (load=30) -> P3
  Final loads: [40, 40, 30]
  Rejected tasks: None
  Max load: 40 | Min load: 30 | Imbalance (max - min): 10

Best-Fit assignments:
  Task 1 (load=20) -> P1
  Task 2 (load=10) -> P1
  Task 3 (load=5) -> P1
  Task 4 (load=15) -> P2
  Task 5 (load=25) -> P2
  Task 6 (load=5) -> P1
  Task 7 (load=30) -> P3
  Final loads: [40, 40, 30]
  Rejected tasks: None
  Max load: 40 | Min load: 30 | Imbalance (max - min): 10

Worst-Fit assignments:
  Task 1 (load=20) -> P1
  Task 2 (load=10) -> P2
  Task 3 (load=5) -> P3
  Task 4 (load=15) -> P3
  Task 5 (load=25) -> P2
  Task 6 (load=5) -> P1
  Task 7 (load=30) -> REJECTED (no processor has enough capacity)
  Final loads: [25, 35, 20]
  Rejected tasks: [30]
  Max load: 35 | Min load: 20 | Imbalance (max - min): 15
```
