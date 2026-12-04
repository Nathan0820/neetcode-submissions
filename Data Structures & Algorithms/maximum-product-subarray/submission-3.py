class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]    
        minP, maxP = 1, 1    

        for n in nums:
            candidates = (n, n * minP, n * maxP)
            minP = min(candidates)
            maxP = max(candidates)
            res = max(res, maxP)
        
        return res