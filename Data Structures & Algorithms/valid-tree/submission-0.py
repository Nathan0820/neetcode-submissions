class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        graph = [[] for _ in range(n)]
        seen = set()

        for i, j in edges:
            graph[i].append(j)
            graph[j].append(i)
        
        def dfs(node, parent):
            if node in seen:
                return False
            seen.add(node)
            for neighbor in graph[node]:
                if neighbor == parent:
                    continue
                if not dfs(neighbor, node):
                    return False
            return True
        
        return dfs(0, -1) and len(seen) == n