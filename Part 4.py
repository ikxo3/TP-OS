import threading
import time
from collections import defaultdict


print( "="*60)
print("PART 4: DEADLOCK RECOVERY")
print("="*60)

class Recovery:
    def __init__(self, n_proc, n_res):
        self.n = n_proc
        self.m = n_res
        self.avail = None
        self.alloc = [[0]*n_res for _ in range(n_proc)]
        self.req = [[0]*n_res for _ in range(n_proc)]
        self.priority = [3]*n_proc
        self.held_count = [0]*n_proc
    
    def set_avail(self, avail):
        self.avail = avail.copy()
    
    def request(self, pid, rtype, units=1):
        if self.avail[rtype] >= units:
            self.avail[rtype] -= units
            self.alloc[pid][rtype] += units
            self.held_count[pid] += units
            print(f"P{pid}: Got {units} of R{rtype}")
            return True
        else:
            self.req[pid][rtype] += units
            print(f"P{pid}: Waiting for {units} of R{rtype}")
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
                    return True, list(set(cycle))
        return False, []
    
    def terminate(self, pid):
        print(f"!!! TERMINATING PROCESS P{pid} !!!")
        for r in range(self.m):
            if self.alloc[pid][r] > 0:
                self.avail[r] += self.alloc[pid][r]
                print(f"  Freed {self.alloc[pid][r]} of R{r}")
                self.alloc[pid][r] = 0
                self.req[pid][r] = 0
        self.held_count[pid] = 0
        return True
    
    def preempt(self, from_p, to_p, rtype, units):
        if self.alloc[from_p][rtype] >= units:
            self.alloc[from_p][rtype] -= units
            self.held_count[from_p] -= units
            self.req[to_p][rtype] -= units
            self.alloc[to_p][rtype] += units
            print(f"  Preempted {units} of R{rtype} from P{from_p} to P{to_p}")
            return True
        return False
    
    def recover_termination(self, deadlocked):
        print("--- Recovery by Process Termination ---")
        for p in sorted(deadlocked, key=lambda x: self.priority[x], reverse=True):
            self.terminate(p)
            dead, _ = self.detect()
            if not dead:
                print(f"Deadlock resolved after terminating P{p}")
                return True
        return False
    
    def recover_preemption(self, deadlocked):
        print("--- Recovery by Resource Preemption ---")
        for p in deadlocked:
            for r in range(self.m):
                if self.req[p][r] > 0:
                    for h in range(self.n):
                        if h != p and self.alloc[h][r] > 0:
                            units = min(self.req[p][r], self.alloc[h][r])
                            self.preempt(h, p, r, units)
                            dead, _ = self.detect()
                            if not dead:
                                print("Deadlock resolved by preemption")
                                return True
        return False
    
    def print_state(self):
        print("--- System State ---")
        print(f"Available: {self.avail}")
        print("Allocation:")
        for i in range(self.n):
            print(f"  P{i}: {self.alloc[i]} (holds {self.held_count[i]})")
        print("Request:")
        for i in range(self.n):
            print(f"  P{i}: {self.req[i]}")

print("--- Testing Recovery ---")
rec = Recovery(3, 2)
rec.set_avail([1,1])
rec.priority = [1,5,3]

rec.request(0,0,1)
rec.request(1,1,1)
rec.request(0,1,1)
rec.request(1,0,1)

dead, procs = rec.detect()
if dead:
    print(f"Deadlocked processes: {procs}")
    rec.recover_termination(procs)
    rec.print_state()

