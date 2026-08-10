from multiprocessing import Process

def task():
    print("Hello from Process")

if __name__ == "__main__":
    p = Process(target=task)

    p.start()

    p.join()