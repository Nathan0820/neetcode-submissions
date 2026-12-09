class DSU:
    def __init__(self, n):
        self.parents = list(range(n))
        self.size = [1] * n
        self.components = n
    
    def find(self, x):
        if self.parents[x] != x:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]
    
    def union(self, a, b):
        rootA = self.find(a)
        rootB = self.find(b)

        if rootA == rootB:
            return False
        
        if self.size[rootA] > self.size[rootB]:
            rootA, rootB = rootB, rootA
        
        self.parents[rootB] = rootA
        self.size[rootA] += self.size[rootB]
        self.components -= 1

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = DSU(n)
        for u, v in edges:
            dsu.union(u, v)
        return dsu.components