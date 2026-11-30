class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pac, atl = set(), set()
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        rows, cols = len(heights), len(heights[0])

        def dfs(r, c, seen, prevHeight):
            if (
                (r, c) in seen or
                min(r, c) < 0 or
                r >= rows or
                c >= cols or
                heights[r][c] < prevHeight
            ):
                return
            
            seen.add((r, c))
            for dr, dc in directions:
                dfs(r + dr, c + dc, seen, heights[r][c])
        

        for r in range(rows):
            dfs(r, 0, pac, heights[r][0])
            dfs(r, cols - 1, atl, heights[r][cols - 1])
        
        for c in range(cols):
            dfs(0, c, pac, heights[0][c])
            dfs(rows - 1, c, atl, heights[rows - 1][c])
        
        res = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in pac and (r, c) in atl:
                    res.append([r, c])
        return res