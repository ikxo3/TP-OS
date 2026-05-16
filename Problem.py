import threading
import time
from collections import defaultdict

print("DEADLOCK SCENARO - Two processes holding resources")
print("="*60)

res1 = threading.Lock()
res2 = threading.Lock()

def task_A():
    print("Process A: Acquiring resource 1")
    res1.acquire()
    print("Process A: Got resource 1")
    time.sleep(0.1)
    print("Process A: Trying to get resource 2")
    res2.acquire()
    print("Process A: Got resource 2")
    res2.release()
    res1.release()

def task_B():
    print("Process B: Acquiring resource 2")
    res2.acquire()
    print("Process B: Got resource 2")
    time.sleep(0.1)
    print("Process B: Trying to get resource 1")
    res1.acquire()
    print("Process B: Got resource 1")
    res1.release()
    res2.release()

t1 = threading.Thread(target=task_A)
t2 = threading.Thread(target=task_B)

t1.start()
t2.start()
t1.join()
t2.join()

print("NOTE: Program may hang due to deadlock!")
