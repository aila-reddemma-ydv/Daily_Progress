import numpy as np

arr = np.array([10, 20.5, 30])

print(arr)
print(arr.dtype)

'''Q: Can NumPy store heterogeneous data?

Answer:
Yes, but only in limited ways:

Automatic type promotion: NumPy converts all elements to a common compatible type (e.g., int + float → float64, int + str → Unicode strings).
Using dtype=object: NumPy can store mixed Python objects, but this sacrifices the performance and memory efficiency that make NumPy useful for numerical computing.

So, although heterogeneous storage is possible, NumPy is fundamentally designed for homogeneous data.'''