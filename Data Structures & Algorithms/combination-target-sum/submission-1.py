class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        elements = []

        def dfs(i, remain):
            if remain == 0:
                res.append(elements[:])
                return
            
            if remain < 0 or i >= len(nums):
                return
            
            elements.append(nums[i])
            dfs(i, remain - nums[i])
            elements.pop()
            dfs(i + 1, remain)
        
        dfs(0, target)
        return res
