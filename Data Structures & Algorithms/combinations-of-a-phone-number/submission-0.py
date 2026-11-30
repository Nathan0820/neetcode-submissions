class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []
            
        numToChar = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs", 
            "8": "tuv",
            "9": "wxyz"
        }

        res = []

        def backtrack(start, path):
            if len(path) == len(digits):
                res.append(path)
                return
            
            for i in range(start, len(digits)):
                chars = numToChar[digits[i]]
                for c in chars:
                    path += c
                    backtrack(i + 1, path)
                    path = path[:-1]
        
        backtrack(0, "")
        return res