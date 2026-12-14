class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)

        for u, v, w in times:
            graph[u].append((v, w))
        
        heap = [(0, k)]
        seen = set()
        res = 0

        while heap:
            time, node = heapq.heappop(heap)
            if node in seen:
                continue
            
            seen.add(node)
            res = time
        
            for nei, weight in graph[node]:
                if nei not in seen:
                    heapq.heappush(heap, (time + weight, nei))
        return res if len(seen) == n else -1
