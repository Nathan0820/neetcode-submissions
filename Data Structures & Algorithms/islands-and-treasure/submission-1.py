class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # loop each cell
        # if cell == INF, run bfs 
        # bfs returns the shortest distance to a treasure (0)
        # cell = bfs(cell)

        
        INF = 2147483647
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        q = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))

        while q:
            r, c = q.popleft()
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (
                    min(nr, nc) < 0 or
                    nr >= rows or
                    nc >= cols or
                    grid[nr][nc] != INF 
                ):
                    continue
                grid[nr][nc] = grid[r][c] + 1
                q.append((nr, nc))
        
            


                
        
