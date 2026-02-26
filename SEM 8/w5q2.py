import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60, 70])

print("Array:", arr)

# Indexing  
print("First element:", arr[0])
print("Last element:", arr[-1])
print("Element at index 3:", arr[3])


# Slicing
print("Elements from index 1 to 4:", arr[1:5])
print("First three elements:", arr[:3])
print("Elements from index 3 to end:", arr[3:])
print("Every second element:", arr[::2])
