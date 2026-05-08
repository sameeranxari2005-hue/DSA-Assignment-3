import time
import random
import sys

# Increase recursion depth for QuickSort on sorted datasets
sys.setrecursionlimit(20000)

# --- ALGORITHM IMPLEMENTATIONS ---

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# --- BENCHMARKING CODE ---

def generate_data(size, order):
    if order == "random":
        return [random.randint(0, size) for _ in range(size)]
    elif order == "sorted":
        return list(range(size))
    elif order == "reverse":
        return list(range(size, 0, -1))

sizes = [1000, 5000, 10000]
orders = ["random", "sorted", "reverse"]
algorithms = [
    ("Insertion Sort", insertion_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort", quick_sort)
]

print(f"{'Algorithm':<20} | {'Size':<10} | {'Order':<10} | {'Time (s)':<10}")
print("-" * 60)

for size in sizes:
    for order in orders:
        for name, func in algorithms:
            data = generate_data(size, order)
            
            start = time.time()
            func(data.copy())
            end = time.time()
            
            print(f"{name:<20} | {size:<10} | {order:<10} | {end-start:.5f}")