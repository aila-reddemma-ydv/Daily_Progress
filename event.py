import threading
import time

event = threading.Event()

def worker():
    print("Waiting...")
    event.wait()
    print("Started!")

threading.Thread(target=worker).start()

time.sleep(3)

event.set()