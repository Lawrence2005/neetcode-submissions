from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = [0 for _ in range(26)]
        for t in tasks:
            counts[ord(t) - ord('A')] += 1
        
        heap = []
        for i in range(len(counts)):
            if counts[i] > 0:
                heapq.heappush(heap, -counts[i])
        
        q = deque([])
        time = 0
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