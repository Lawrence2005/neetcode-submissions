from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = {}
        for t in tasks:
            if t not in counts:
                counts[t] = 0
            counts[t] += 1
        
        heap = []
        for t, c in counts.items():
            heapq.heappush(heap, -c)
        
        time = 0
        q = deque([])
        while heap or q:
            time += 1
            if heap:
                count = heapq.heappop(heap)
                newCount = count + 1
                if newCount != 0:
                    q.append((newCount, time + n))

            if q and q[0][1] == time:
                ready = q.popleft()
                heapq.heappush(heap, ready[0])
        return time