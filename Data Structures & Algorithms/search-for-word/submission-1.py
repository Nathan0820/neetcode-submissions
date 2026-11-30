class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        seen = set()
        rows, cols = len(board), len(board[0])

        def backtrack(r, c, i):
            if i == len(word):
                return True
            
            if (
                (r, c) in seen or
                min(r, c) < 0 or
                r >= rows or 
                c >= cols or
                board[r][c] != word[i]
            ):
                return False
            
            seen.add((r, c))
            res = (
                backtrack(r + 1, c, i + 1) or
                backtrack(r, c + 1, i + 1) or
                backtrack(r - 1, c, i + 1) or
                backtrack(r, c - 1, i + 1)
            )
            seen.remove((r, c))
            return res
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and backtrack(r, c, 0):
                    return True
        return False