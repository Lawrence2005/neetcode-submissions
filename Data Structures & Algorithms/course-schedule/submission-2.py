from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        inDeg = {c: 0 for c in range(numCourses)}
        preReqs = {c: set() for c in range(numCourses)}
        
        for pair in prerequisites:
            inDeg[pair[0]] += 1
            preReqs[pair[1]].add(pair[0])
        
        q = deque([])
        for c in inDeg:
            if inDeg[c] == 0:
                q.append(c)
        
        result = []
        while q:
            currC = q.popleft()
            result.append(currC)
            for c in preReqs[currC]:
                inDeg[c] -= 1
                if inDeg[c] == 0:
                    q.append(c)
        return True if len(result) == numCourses else False