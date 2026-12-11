# Load Balancing Simulation - First-Fit Algorithm (capacity-based)
#
# Rule: scan processors in order (P1, P2, P3, ...) and assign the task to the
# FIRST processor that still has enough remaining capacity.
# A task that fits on no processor is rejected.

CAPACITY = 40                    # fixed capacity of every processor
num_processors = 3
tasks = [20, 10, 5, 15, 25, 5, 30]  # workload of each task

loads = [0] * num_processors     # current load on each processor
rejected = []                    # tasks that could not be placed

for i, task in enumerate(tasks, start=1):
    chosen = None
    for p in range(num_processors):
        # remaining capacity = CAPACITY - current load
        if CAPACITY - loads[p] >= task:
            chosen = p           # first processor that fits
            break                # stop scanning: first fit wins

    if chosen is None:
        rejected.append(task)
        print(f"Task {i} (load={task}) REJECTED - no processor has enough capacity")
    else:
        loads[chosen] += task
        print(f"Task {i} (load={task}) assigned to Processor {chosen + 1}")

print("\nFinal Processor Loads:")
for p, load in enumerate(loads):
    print(f"Processor {p + 1}: {load} / {CAPACITY}")
print(f"Rejected tasks: {rejected if rejected else 'None'}")
