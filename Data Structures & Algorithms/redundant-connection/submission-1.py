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
        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        dsu = DSU(len(edges) + 1)
        for u, v in edges:
            if not dsu.union(u, v):
                return [u, v]
        