from multiprocessing import Pool

def square(x):
    return x * x

if __name__ == "__main__":

    with Pool() as pool:
        result = pool.map(square, [1,2,3,4])

    print(result)

from concurrent.futures import ProcessPoolExecutor

def square(x):
    return x*x

if __name__ == "__main__":

    with ProcessPoolExecutor() as executor:

        result = list(executor.map(square,[1,2,3,4]))

    print(result)