'''NumPy stands for

Numerical Python

It is the most popular Python library used for numerical computations.

It provides a powerful object called an ndarray (N-dimensional array), which is much faster and more memory-efficient than Python's built-in list for numerical data.'''


import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)
print(arr.shape)
print(arr.dtype)


arr = np.array((5, 10, 15))

print(arr)

arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr)

arr = np.array([
    [1, 2],
    [3, 4, 5]
], dtype=object)

arr = np.array([
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
])

print(arr)

arr = np.zeros(5)

print(arr)

arr = np.zeros((3,4))

print(arr)

arr = np.zeros((2,3,4))

print(arr)

arr = np.ones(5)

print(arr)

arr = np.ones((2,3))

print(arr)

arr = np.full(5, 100)

print(arr)

arr = np.arange(5)

print(arr)

arr = np.arange(2,10)

print(arr)

arr = np.arange(0,20,2)

print(arr)

'''What is linspace()?

Instead of specifying the step size, you specify how many values you want.'''

arr = np.linspace(0,10,5)

print(arr)

arr = np.array([
    [5, 10, 15],
    [20, 25, 30]
])

print(type(arr))
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)
print(arr.itemsize)
print(arr.nbytes)

arr = np.array([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])

print(arr[:,1])
print(arr[:,1:])
print(arr[1:,1:])