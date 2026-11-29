class Solution:
    def solve(self, board: List[List[str]]) -> None:
        reachable = set()
        rows, cols = len(board), len(board[0])
        directions = [(0, 1), (1 ,0), (-1, 0), (0, -1)]

        def dfs(r, c):
            if (
                (r, c) in reachable or
                min(r, c) < 0 or
                r >= rows or
                c >= cols or
                board[r][c] == 'X'
            ): 
                return
            
            reachable.add((r, c))
            for dr, dc in directions:
                dfs(r + dr, c + dc)
            
            
        
        for r in range(rows):
            dfs(r, 0)
            dfs(r, cols - 1)
        
        for c in range(cols):
            dfs(0, c)
            dfs(rows - 1, c)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O' and (r, c) not in reachable:
                    board[r][c] = 'X'
