import numpy as np

arr1 = np.array([14, 28, 34, 10, 25])
arr2 = np.array([1, 2, 3, 4, 5])

addition = arr1 + arr2
subtraction = arr1 - arr2
multiplication = arr1 * arr2
division = np.round(arr1 / arr2, 2)   
modulus = arr1 % arr2

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
print("Modulus:", modulus)
