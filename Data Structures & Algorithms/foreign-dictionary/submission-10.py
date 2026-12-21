from collections import deque
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adjList = {c: set() for w in words for c in w}
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            shorter = min(len(w1), len(w2))
            if w1[:shorter] == w2[:shorter] and len(w1) > len(w2):
                return ""
            
            for l in range(shorter):
                if w1[l] != w2[l]:
                    adjList[w1[l]].add(w2[l])
                    break
        
        inDeg = {letter: 0 for letter in adjList}
        for letter in adjList:
            for nextL in adjList[letter]:
                inDeg[nextL] += 1
        
        q = deque([])
        for letter in inDeg:
            if inDeg[letter] == 0:
                q.append(letter)
        
        result = []
        while q:
            currL = q.popleft()
            result.append(currL)
            for nextL in adjList[currL]:
                inDeg[nextL] -= 1
                if inDeg[nextL] == 0:
                    q.append(nextL)
        
        return ''.join(result) if len(result) == len(adjList) else ""