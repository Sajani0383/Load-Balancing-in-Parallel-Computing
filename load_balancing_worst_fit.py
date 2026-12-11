# Load Balancing Simulation - Worst-Fit Algorithm (capacity-based)
#
# Rule: among processors with enough remaining capacity, choose the one with
# the MOST remaining capacity. Ties go to the lowest-numbered processor.
# A task that fits on no processor is rejected.

CAPACITY = 40                    # fixed capacity of every processor
num_processors = 3
tasks = [20, 10, 5, 15, 25, 5, 30]  # workload of each task

loads = [0] * num_processors     # current load on each processor
rejected = []                    # tasks that could not be placed

for i, task in enumerate(tasks, start=1):
    chosen = None
    largest_remaining = None     # largest remaining capacity seen so far
    for p in range(num_processors):
        remaining = CAPACITY - loads[p]
        if remaining >= task:                 # candidate: task fits here
            if largest_remaining is None or remaining > largest_remaining:
                largest_remaining = remaining # roomier processor found
                chosen = p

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
