import threading
from math import log2, floor

def max_heapify(arr, n, i):
    """Standard max heapify function"""
    largest = i
    l = 2 * i + 1
    r = 2 * i + 2
    
    if l < n and arr[l] > arr[largest]:
        largest = l

    if r < n and arr[r] > arr[largest]:
        largest = r

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        max_heapify(arr, n, largest)

def parallel_heapify(arr):
    n = len(arr)
    max_level = floor(log2(n))

    # Go from bottom-most internal level up to root
    for level in range(max_level, -1, -1):
        threads = []
        start = 2**level - 1
        end = min(2**(level + 1) - 1, n)

        for i in range(start, end):
            if i < n // 2:  # Only internal nodes
                t = threading.Thread(target=max_heapify, args=(arr, n, i))
                threads.append(t)
                t.start()

        for t in threads:
            t.join()

def heap_sort(arr):
    n = len(arr)
    parallel_heapify(arr)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]  # Move max to end
        max_heapify(arr, i, 0)

# Tree visualization
def print_tree(arr):
    n = len(arr)
    levels = floor(log2(n)) + 1
    idx = 0

    for lvl in range(levels):
        count = 2 ** lvl
        line = ""
        for _ in range(count):
            if idx >= n:
                break
            line += f"{arr[idx]:>3} "
            idx += 1
        print(line.center(80))

# Example usage
arr = [9, 4, 7, 1, -2, 6, 5]
print("Original array:")
print_tree(arr)

heap_sort(arr)

print("\nSorted array:")
print_tree(arr)
