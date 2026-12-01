class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(len(edges) + 1)]

        def dfs(node, parent):
            if node in seen:
                return False
            seen.add(node)
            for n in adj[node]:
                if n == parent:
                    continue
                if not dfs(n, node):
                    return False
            return True
        
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
            seen = set()

            if not dfs(u, -1):
                return [u, v]
        return []

