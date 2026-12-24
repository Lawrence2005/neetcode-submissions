class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        dp = [[False for _ in range(len(s))] for _ in range(len(s))]
        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s)):
                if s[i] != s[j]:
                    dp[i][j] = False
                    continue
                
                if j - i <= 1:
                    dp[i][j] = True
                    count += 1
                else:
                    dp[i][j] = dp[i + 1][j - 1]
                    if dp[i][j]:
                        count += 1
        return count