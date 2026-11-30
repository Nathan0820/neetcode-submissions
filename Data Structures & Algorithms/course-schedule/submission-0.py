class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for i, j in prerequisites:
            graph[j].append(i)
        
        # 0: not visited, 1: visiting, 2: visited 
        state = [0] * numCourses

        def dfs(node):
            if state[node] == 1:
                return False
            
            if state[node] == 2:
                return True
            
            state[node] = 1
            for neighbor in graph[node]:
                if not dfs(neighbor):
                    return False
            state[node] = 2
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True
