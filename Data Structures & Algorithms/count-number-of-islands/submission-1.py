class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        seen = set()


        def dfs(r, c):
            if (
                (r, c) in seen or
                min(r, c) < 0 or
                r >= rows or
                c >= cols or
                grid[r][c] == "0"
            ):
                return 
            
            seen.add((r, c))
            for dr, dc in directions:
                dfs(r + dr, c + dc)
            return True
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and dfs(r, c):
                    res += 1
        
        return res