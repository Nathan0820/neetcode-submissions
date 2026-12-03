class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        '''
        [1,2,3]

        dp = [0, 0, 1, 2]
        '''

        n = len(cost)
        dp = [0] * (n + 1)

        for i in range(2, n + 1):
            dp[i] = min(
                dp[i - 1] + cost[i - 1], 
                dp[i - 2] + cost[i - 2])
        print(dp)
        return dp[n]