# ===============================================
# LOAD BALANCING IN PARALLEL COMPUTING SYSTEMS
# ===============================================
# Author: Sajani G
# Language: Python
# Libraries: Matplotlib
# Description:
# Simulate workload distribution among multiple processors
# using three capacity-based algorithms — First-Fit, Best-Fit, and Worst-Fit.
# Every processor has a fixed CAPACITY. A task that fits on no processor
# is rejected. Results are compared with a grouped bar chart.

import matplotlib.pyplot as plt

DEFAULT_CAPACITY = 40


# ---------- Algorithm 1: FIRST-FIT ----------
# Scan processors in order (P1, P2, P3, ...) and assign the task to the
# FIRST processor that still has enough remaining capacity.
def first_fit(tasks, num_processors, capacity=DEFAULT_CAPACITY):
    loads = [0] * num_processors
    rejected = []
    print("First-Fit assignments:")
    for i, task in enumerate(tasks, start=1):
        chosen = None
        for p in range(num_processors):
            if capacity - loads[p] >= task:
                chosen = p
                break  # first processor that fits wins
        if chosen is None:
            rejected.append(task)
            print(f"  Task {i} (load={task}) -> REJECTED (no processor has enough capacity)")
        else:
            loads[chosen] += task
            print(f"  Task {i} (load={task}) -> P{chosen + 1}")
    return loads, rejected


# ---------- Algorithm 2: BEST-FIT ----------
# Among processors with enough remaining capacity, choose the one that
# will have the LEAST remaining capacity after placing the task (tightest fit).
# Ties go to the lowest-numbered processor.
def best_fit(tasks, num_processors, capacity=DEFAULT_CAPACITY):
    loads = [0] * num_processors
    rejected = []
    print("Best-Fit assignments:")
    for i, task in enumerate(tasks, start=1):
        chosen = None
        smallest_left = None
        for p in range(num_processors):
            remaining = capacity - loads[p]
            if remaining >= task:
                left_after = remaining - task
                if smallest_left is None or left_after < smallest_left:
                    smallest_left = left_after
                    chosen = p
        if chosen is None:
            rejected.append(task)
            print(f"  Task {i} (load={task}) -> REJECTED (no processor has enough capacity)")
        else:
            loads[chosen] += task
            print(f"  Task {i} (load={task}) -> P{chosen + 1}")
    return loads, rejected


# ---------- Algorithm 3: WORST-FIT ----------
# Among processors with enough remaining capacity, choose the one with the
# MOST remaining capacity (before placing the task).
# Ties go to the lowest-numbered processor.
def worst_fit(tasks, num_processors, capacity=DEFAULT_CAPACITY):
    loads = [0] * num_processors
    rejected = []
    print("Worst-Fit assignments:")
    for i, task in enumerate(tasks, start=1):
        chosen = None
        largest_remaining = None
        for p in range(num_processors):
            remaining = capacity - loads[p]
            if remaining >= task:
                if largest_remaining is None or remaining > largest_remaining:
                    largest_remaining = remaining
                    chosen = p
        if chosen is None:
            rejected.append(task)
            print(f"  Task {i} (load={task}) -> REJECTED (no processor has enough capacity)")
        else:
            loads[chosen] += task
            print(f"  Task {i} (load={task}) -> P{chosen + 1}")
    return loads, rejected


# ---------- Helper: print loads, rejected tasks and a comparison summary ----------
def report(name, loads, rejected):
    print(f"  Final loads: {loads}")
    print(f"  Rejected tasks: {rejected if rejected else 'None'}")
    max_load, min_load = max(loads), min(loads)
    print(f"  Max load: {max_load} | Min load: {min_load} | "
          f"Imbalance (max - min): {max_load - min_load}\n")


# ---------- MAIN SIMULATION FUNCTION ----------
def simulate_load_balancing(tasks, num_processors, capacity=DEFAULT_CAPACITY):
    print("=====================================")
    print("LOAD BALANCING SIMULATION")
    print("=====================================")
    print(f"Tasks: {tasks}")
    print(f"Number of Processors: {num_processors}")
    print(f"Capacity per Processor: {capacity}\n")

    # Run all three algorithms
    first_result, first_rej = first_fit(tasks, num_processors, capacity)
    report("First-Fit", first_result, first_rej)
    best_result, best_rej = best_fit(tasks, num_processors, capacity)
    report("Best-Fit", best_result, best_rej)
    worst_result, worst_rej = worst_fit(tasks, num_processors, capacity)
    report("Worst-Fit", worst_result, worst_rej)

    # ---------- Visualization ----------
    x = range(num_processors)

    plt.figure(figsize=(9, 6))
    plt.bar([i - 0.25 for i in x], first_result, width=0.25, label='First-Fit')
    plt.bar(x, best_result, width=0.25, label='Best-Fit')
    plt.bar([i + 0.25 for i in x], worst_result, width=0.25, label='Worst-Fit')
    plt.axhline(y=capacity, color='red', linestyle='--', label=f'Capacity ({capacity})')

    plt.xticks(list(x), [f"P{i + 1}" for i in x])
    plt.xlabel("Processors")
    plt.ylabel("Total Workload")
    plt.title("Comparison of Load Balancing Algorithms")
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()


# ---------- RUN THE SIMULATION ----------
# You can modify these values for testing.
tasks = [20, 10, 5, 15, 25, 5, 30]
num_processors = 3
capacity = 40

simulate_load_balancing(tasks, num_processors, capacity)
