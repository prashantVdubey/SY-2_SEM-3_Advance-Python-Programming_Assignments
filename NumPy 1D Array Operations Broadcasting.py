import numpy as np

# 1. Create a 1D array containing numbers 1 to 10
arr = np.arange(1, 11)
print("Original Array:", arr)

# 2. Slicing operations
print("First 5 elements (arr[:5]):", arr[:5])
print("Elements from index 2 to 6 (arr[2:7]):", arr[2:7])
print("Every 2nd element (arr[::2]):", arr[::2])

# 3. Statistical measures
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# 4. Broadcasting (applying scalar math across the entire array without loops)
added_arr = arr + 10
multiplied_arr = arr * 2
print("After Broadcasting (+10):", added_arr)
print("After Broadcasting (*2): ", multiplied_arr)
