class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        visited = set()
        rows, cols = len(grid), len(grid[0])

        def dfs(r, c):
            if (
                (r, c) in visited or
                min(r, c) < 0 or 
                r >= rows or
                c >= cols or
                not grid[r][c]             
            ):
                return 0
            
            visited.add((r, c))
            area = 1
            
            for dr, dc in directions:
                area += dfs(r + dr, c + dc)
            return area

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]:
                    res = max(res, dfs(r, c))
        return res