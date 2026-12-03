class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        def rob_range(start: int, end: int) -> int:
            # best total using houses in nums[start..end], inclusive
            prev2, prev1 = 0, 0
            for i in range(start, end + 1):
                prev2, prev1 = prev1, max(prev1, prev2 + nums[i])
            return prev1

        n = len(nums)
        return max(rob_range(0, n - 2), rob_range(1, n - 1))