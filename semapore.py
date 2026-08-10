#A semaphore allows multiple threads into a critical section, up to a limit.

import threading
import time

semaphore = threading.Semaphore(2)

def worker(name):
    with semaphore:
        print(f"{name} entered")
        time.sleep(2)
        print(f"{name} exited")

for i in range(5):
    threading.Thread(target=worker, args=(f"T{i}",)).start()