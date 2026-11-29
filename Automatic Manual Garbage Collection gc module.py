import gc
import sys
import time
import tracemalloc


class Node:
    def __init__(self, name):
        self.name = name
        self.partner = None  # Will be used to create a circular reference


def create_circular_garbage(count):
    for i in range(count):
        a = Node(f"A_{i}")
        b = Node(f"B_{i}")
        # Circular reference: a points to b, and b points back to a
        a.partner = b
        b.partner = a


if __name__ == "__main__":
    # 1. Inspect automatic GC thresholds (Gen 0, Gen 1, Gen 2)
    print("GC Enabled:", gc.isenabled())
    print("Default GC Thresholds (Gen0, Gen1, Gen2):", gc.get_threshold())

    # 2. Demonstrate Reference Counting
    sample = [1, 2, 3]
    print("Reference count of 'sample':", sys.getrefcount(sample) - 1)

    # 3. Disable automatic GC and track memory during circular reference creation
    gc.disable()
    tracemalloc.start()

    create_circular_garbage(50000)
    current_mem, peak_mem = tracemalloc.get_traced_memory()
    print(f"\nMemory BEFORE manual gc.collect(): {current_mem / 1024:.2f} KB")

    # 4. Trigger manual garbage collection and measure execution time
    start_time = time.perf_counter()
    unreachable_collected = gc.collect()
    gc_duration = (time.perf_counter() - start_time) * 1000

    after_mem, _ = tracemalloc.get_traced_memory()
    print(f"Unreachable cyclic objects collected: {unreachable_collected}")
    print(f"Memory AFTER manual gc.collect():  {after_mem / 1024:.2f} KB")
    print(f"Manual GC Execution Time:          {gc_duration:.2f} ms")

    tracemalloc.stop()
    gc.enable()
