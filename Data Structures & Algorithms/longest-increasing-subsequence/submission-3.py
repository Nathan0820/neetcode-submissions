from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = []

        for x in nums:
            id = bisect_left(tails, x)
            if id == len(tails):
                tails.append(x)
            else:
                tails[id] = x
        return len(tails)