class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float('inf') for _ in range(amount + 1)]
        dp[0] = 0
        for c in coins:
            for amt in range(c, len(dp)):
                dp[amt] = min(dp[amt], dp[amt - c] + 1)
        return dp[-1] if dp[-1] != float('inf') else -1