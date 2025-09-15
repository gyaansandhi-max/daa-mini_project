def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
if __name__ == "__main__":
    import random
    arr = [random.randint(1, 100) for _ in range(10)]
    print("Original array:", arr)
    merge_sort(arr)
    print("Sorted array:", arr)









# Multithreaded.py

import threading

def threaded_merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        # Threads for left and right half
        t1 = threading.Thread(target=threaded_merge_sort, args=(L,))
        t2 = threading.Thread(target=threaded_merge_sort, args=(R,))
        
        t1.start()
        t2.start()
        t1.join()
        t2.join()

        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

# Example usage
if __name__ == "__main__":
    arr = [38, 27, 43, 3, 9, 82, 10]
    print("Original array:", arr)
    threaded_merge_sort(arr)
    print("Sorted array:", arr)






# Time_comparison.py

import random
import time

from merge import merge_sort
from multithreaded import threaded_merge_sort

def run_test(n=100000):
    arr = [random.randint(0, 1000000) for _ in range(n)]

    arr1 = arr[:]
    arr2 = arr[:]

    # Normal merge sort timing
    start = time.time()
    merge_sort(arr1)
    end = time.time()
    print(f"Normal Merge Sort Time: {end - start:.5f} sec")

    # Multithreaded merge sort timing
    start = time.time()
    threaded_merge_sort(arr2)
    end = time.time()
    print(f"Multithreaded Merge Sort Time: {end - start:.5f} sec")

if __name__ == "__main__":
    run_test(20000)
