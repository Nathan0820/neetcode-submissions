class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for stone in stones:
            heapq.heappush(heap, -stone)
        

        while len(heap) > 1:
            x, y = -1 * heapq.heappop(heap), -1 * heapq.heappop(heap)
            remain = x - y
            if remain > 0:
                heapq.heappush(heap, -remain)
        
        return -1 * heapq.heappop(heap) if len(heap) == 1 else 0