from collections import deque

class Solution:
    DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    def numIslands(self, grid: List[List[str]]) -> int:
        self.g = grid
        count = 0
        self.marked = [[False for _ in range(len(grid[0]))] for _ in range(len(grid))]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '0' or self.marked[i][j]:
                    continue
                
                count += 1
                self.marked[i][j] = True
                self.mark(self.marked, (i, j))
        return count
    
    def mark(self, marked, currPos):
        q = deque([currPos])
        while q:
            curr = q.popleft()
            for d in self.DIRECTIONS:
                nextP = (curr[0] + d[0], curr[1] + d[1])
                if not (0 <= nextP[0] < len(self.g) and 0 <= nextP[1] < len(self.g[0])):
                    continue
                
                if self.g[nextP[0]][nextP[1]] == '0' or marked[nextP[0]][nextP[1]]:
                    continue
                
                marked[nextP[0]][nextP[1]] = True
                q.append(nextP)
        return