class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        res = [-s for s in stones]
        heapq.heapify(res)

        while res and len(res) > 1:
            x, y = -heapq.heappop(res), -heapq.heappop(res)
            if x - y > 0:
                heapq.heappush(res, -(x - y))
        
        return -res[0] if res else 0


        