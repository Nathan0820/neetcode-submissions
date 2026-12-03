class Solution:
    def rob(self, nums: List[int]) -> int:
        def rob1(nums: List[int]) -> int:
            if len(nums) == 1:
                return nums[0]

            n = len(nums)
            dp = [0] * n
            dp[0], dp[1] = nums[0], max(nums[0], nums[1])

            for i in range(2, n):
                dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
            
            return dp[-1]

        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
        nums1, nums2 = nums[:-1], nums[1:]
        return max(rob1(nums1), rob1(nums2))