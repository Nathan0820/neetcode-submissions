class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n)]
        seen = set()
        res = 0

        for i, j in edges:
            graph[i].append(j)
            graph[j].append(i)

        def dfs(node):
            if node in seen:
                return False
            seen.add(node)
            for n in graph[node]:
                dfs(n)
            return True
        
        for node in range(n):
            if dfs(node):
                res += 1
        return res
 