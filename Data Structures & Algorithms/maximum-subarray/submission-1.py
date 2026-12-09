class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur, res = 0, float('-inf')

        for num in nums:
            cur = max(num, cur + num)
            res = max(res, cur)
        
        return res