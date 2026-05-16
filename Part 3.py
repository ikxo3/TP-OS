import threading
import time
from collections import defaultdict

print( "="*60)
print("PART 3: DEADLOCK DETECTION")
print("="*60)

class Detector:
    def __init__(self, n_proc, n_res):
        self.n = n_proc
        self.m = n_res
        self.avail = None
        self.alloc = [[0]*n_res for _ in range(n_proc)]
        self.req = [[0]*n_res for _ in range(n_proc)]
    
    def set_avail(self, avail):
        self.avail = avail.copy()
    
    def request(self, pid, rtype, units=1):
        if self.avail[rtype] >= units:
            self.avail[rtype] -= units
            self.alloc[pid][rtype] += units
            print(f"P{pid}: Got {units} of R{rtype}")
            return True
        else:
            self.req[pid][rtype] += units
            print(f"P{pid}: Waiting for {units} of R{rtype}")
            return False
    
    def release(self, pid, rtype, units=1):
        if self.alloc[pid][rtype] >= units:
            self.alloc[pid][rtype] -= units
            self.avail[rtype] += units
            print(f"P{pid}: Released {units} of R{rtype}")
            return True
        return False
    
    def detect(self):
        graph = defaultdict(set)
        for i in range(self.n):
            for r in range(self.m):
                if self.req[i][r] > 0:
                    for j in range(self.n):
                        if i != j and self.alloc[j][r] > 0:
                            graph[i].add(j)
        
        visited = set()
        rec_stack = set()
        
        def dfs(node, path):
            visited.add(node)
            rec_stack.add(node)
            path.append(node)
            
            for nb in graph.get(node, []):
                if nb not in visited:
                    result = dfs(nb, path)
                    if result:
                        return result
                elif nb in rec_stack:
                    idx = path.index(nb)
                    return path[idx:] + [nb]
            
            rec_stack.remove(node)
            return None
        
        for p in range(self.n):
            if p not in visited:
                cycle = dfs(p, [])
                if cycle:
                    print(f"!!! DEADLOCK DETECTED !!!")
                    print(f"Processes involved: {list(set(cycle))}")
                    print(f"Cycle: {' -> '.join(map(str, cycle))}")
                    return True, list(set(cycle))
        
        print("No deadlock detected")
        return False, []

print("--- Testing Detection ---")
detect = Detector(3, 2)
detect.set_avail([1,1])

detect.request(0,0,1)
detect.request(1,1,1)
detect.request(0,1,1)
detect.request(1,0,1)

detect.detect()