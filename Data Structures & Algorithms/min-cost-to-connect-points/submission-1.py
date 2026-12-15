class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        visited = [False] * n
        minDist = [float('inf')] * n
        minDist[0] = 0
        res = 0

        for _ in range(n):
            node = -1
            for i in range(n):
                if not visited[i]:
                    if node == -1 or minDist[i] < minDist[node]:
                        node = i
            
            visited[node] = True
            res += minDist[node]

            x1, y1 = points[node]

            for nei in range(n):
                if not visited[nei]:
                    x2, y2 = points[nei]
                    dist = abs(x1 - x2) + abs(y1 - y2)
                    minDist[nei] = min(minDist[nei], dist)

        return res
