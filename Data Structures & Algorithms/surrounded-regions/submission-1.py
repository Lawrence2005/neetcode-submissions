from collections import deque

class Solution:
    DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])
        q = deque([])
        for i in range(m):
            if board[i][0] == 'O':
                q.append((i, 0))
            if board[i][-1] == 'O':
                q.append((i, n - 1))
        for i in range(n):
            if board[0][i] == 'O':
                q.append((0, i))
            if board[-1][i] == 'O':
                q.append((m - 1, i))
        
        while q:
            curr = q.popleft()
            if board[curr[0]][curr[1]] == 'M':
                continue
            
            board[curr[0]][curr[1]] = 'M'
            for d in self.DIRECTIONS:
                nextR, nextC = curr[0] + d[0], curr[1] + d[1]
                if not (0 <= nextR < m and 0 <= nextC < n):
                    continue
                
                if board[nextR][nextC] == 'O':
                    q.append((nextR, nextC))

        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == 'M':
                    board[i][j] = 'O'

        return