import threading
import time
from collections import defaultdict


print( "="*60)
print("PART 2: DEADLOCK AVOIDANCE (Banker's Algorithm)")
print("="*60)

class Banker:
    def __init__(self, avail, max_need):
        self.n = len(max_need)
        self.m = len(avail)
        self.avail = avail.copy()
        self.max_need = [row.copy() for row in max_need]
        self.alloc = [[0]*self.m for _ in range(self.n)]
        self.need = [[self.max_need[i][j] for j in range(self.m)] for i in range(self.n)]
    
    def is_safe(self):
        work = self.avail.copy()
        finish = [False]*self.n
        seq = []
        
        while len(seq) < self.n:
            found = False
            for i in range(self.n):
                if not finish[i]:
                    can = True
                    for j in range(self.m):
                        if self.need[i][j] > work[j]:
                            can = False
                            break
                    if can:
                        for j in range(self.m):
                            work[j] += self.alloc[i][j]
                        finish[i] = True
                        seq.append(i)
                        found = True
                        break
            if not found:
                return False, []
        return True, seq
    
    def request(self, pid, req):
        print(f"P{pid} requests {req}")
        
        for j in range(self.m):
            if req[j] > self.need[pid][j]:
                print("  DENIED: Exceeds maximum need")
                return False
            
            if req[j] > self.avail[j]:
                print("  DENIED: Not enough resources")
                return False
        
        for j in range(self.m):
            self.avail[j] -= req[j]
            self.alloc[pid][j] += req[j]
            self.need[pid][j] -= req[j]
        
        safe, seq = self.is_safe()
        
        if safe:
            print(f"  GRANTED: System remains safe. Safe sequence: {seq}")
            return True
        else:
            for j in range(self.m):
                self.avail[j] += req[j]
                self.alloc[pid][j] -= req[j]
                self.need[pid][j] += req[j]
            print("  DENIED: Would lead to unsafe state")
            return False
    
    def release(self, pid, rel):
        for j in range(self.m):
            self.alloc[pid][j] -= rel[j]
            self.avail[j] += rel[j]
            self.need[pid][j] += rel[j]
        print(f"P{pid} released {rel}")

print("--- Testing Banker's Algorithm ---")
banker = Banker([3,3,2], [[7,5,3],[3,2,2],[9,0,2]])

print(f"Initial available: {banker.avail}")
safe, seq = banker.is_safe()
print(f"Initial state: {'SAFE' if safe else 'UNSAFE'}, Sequence: {seq}")

banker.request(1, [1,0,2])
banker.request(0, [3,3,0])
banker.request(0, [0,2,0])