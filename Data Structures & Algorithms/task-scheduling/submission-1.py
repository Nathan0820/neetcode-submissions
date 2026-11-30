class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        time = 0
        freq = {}
        heap = []
        q = deque()

        for task in tasks:
            freq[task] = freq.get(task, 0) + 1
        
        heap = [-c for c in freq.values()] 
        heapq.heapify(heap)
        
        while heap or q:
            time += 1
            if heap: 
                freq = heapq.heappop(heap) + 1
                if freq != 0:
                    q.append((freq, time + n))
            if q and q[0][1] == time:
                heapq.heappush(heap, q.popleft()[0])
           
        return time
