import numpy as np

a = np.array([10,20,30])
b = np.array([1,2,3])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a + 5)
print(a > 15)


arr = np.array([
    [[1, 2],
     [3, 4]],

    [[5, 6],
     [7, 8]]
])

for x in np.nditer(arr):
    print(x)

arr = np.array([1, 2, 3, 4])

for x in np.nditer(arr, op_flags=['readwrite']):
    x[...] = x * 2

print(arr)


arr = np.array([
    [[1, 2],
     [3, 4]]
])

for index, value in np.ndenumerate(arr):
    print(index, value)


arr = np.array([1,2,3,4,5,6])

print(arr.reshape(2,-1))

arr = np.array([
    [1,2],
    [3,4]
])

flat = arr.flatten()

print(flat)

arr = np.array([
    [1,2],
    [3,4]
])

r = arr.ravel()

print(r)

arr = np.array([
    [1,2,3],
    [4,5,6]
])

print(np.transpose(arr))