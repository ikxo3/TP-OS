import threading
import time
from collections import defaultdict


print( "="*60)
print("PART 1: DEADLOCK PREVENTION")
print("="*60)

class PreventionSystem:
    def __init__(self, resources):
        self.available = resources.copy()
        self.held = {}
        self.lock = threading.Lock()
    
    def request(self, pid, need):
        with self.lock:
            for i in range(len(self.available)):
                if need[i] > self.available[i]:
                    print(f"P{pid}: Not enough resources, waiting...")
                    return False
            
            for i in range(len(self.available)):
                self.available[i] -= need[i]
            
            self.held[pid] = need.copy()
            print(f"P{pid}: Got all resources {need}")
            print(f"Available: {self.available}")
            return True
    
    def release(self, pid):
        with self.lock:
            if pid in self.held:
                released = self.held[pid]
                for i in range(len(self.available)):
                    self.available[i] += released[i]
                del self.held[pid]
                print(f"P{pid}: Released {released}")
                print(f"Available: {self.available}")

print("--- Testing Prevention ---")
sys = PreventionSystem([3, 2])
sys.request(1, [2, 1])
sys.request(2, [2, 1])
sys.release(1)
sys.request(2, [2, 1])
print("✓ No deadlock occurred!")
