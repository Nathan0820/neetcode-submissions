class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        elements = []
        nums.sort()

        def dfs(i, remain):
            if remain == 0:
                res.append(elements[:])
                return
            
            for j in range(i, len(nums)):
                if nums[j] > remain:
                    return

                elements.append(nums[j])
                dfs(j, remain - nums[j])
                elements.pop()        
        dfs(0, target)
        return res
