class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def isPalindrome(s):
            l, r = 0, len(s) - 1
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        
        res = []

        def backtrack(start, path):
            if start == len(s):
                res.append(path[:])
                return
            
            for i in range(start, len(s)):
                piece = s[start : i + 1]
                if isPalindrome(piece):
                    path.append(piece)
                    backtrack(i + 1, path)
                    path.pop()
        
        backtrack(0, [])
        return res
            