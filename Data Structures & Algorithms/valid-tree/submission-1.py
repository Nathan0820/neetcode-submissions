class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [0] * n
        self.components = n
    
    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])

        return self.parent[node]
    
    def union(self, a, b):
        rootA = self.find(a)
        rootB = self.find(b)

        if rootA == rootB:
            return False

        if self.size[rootA] > self.size[rootB]:
            rootA, rootB = rootB, rootA
        
        self.parent[rootB] = rootA
        self.size[rootA] += self.size[rootB]
        self.components -= 1
        return True


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        dsu = DSU(n)
        for u, v in edges:
            if not dsu.union(u, v):
                return False
        return dsu.components == 1
        