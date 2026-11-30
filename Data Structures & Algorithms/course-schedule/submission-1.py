class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        status = [0] * numCourses

        for i, j in prerequisites:
            graph[j].append(i)

        def dfs(node):
            if status[node] == 1:
                return False
            if status[node] == 2:
                return True
            
            status[node] = 1
            for n in graph[node]:
                if not dfs(n):
                    return False
            status[node] = 2
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True