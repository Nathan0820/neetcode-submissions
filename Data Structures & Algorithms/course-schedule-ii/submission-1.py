class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        # Build graph and count prerequisites for each course
        for course, pre in prerequisites:
            graph[pre].append(course)
            indegree[course] += 1

        # Start with all courses that have no prerequisites
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        res = []

        while queue:
            node = queue.popleft()
            res.append(node)                 # ✅ "take" this course

            for nxt in graph[node]:
                indegree[nxt] -= 1           # one prerequisite satisfied
                if indegree[nxt] == 0:       # 🟢 all prerequisites done
                    queue.append(nxt)
        if len(res) == numCourses:
            return res
        return []