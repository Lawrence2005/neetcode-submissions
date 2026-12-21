class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minT, maxT = 1, max(piles)
        while minT < maxT:
            mid = minT + (maxT - minT) // 2
            hours = 0
            for p in piles:
                hours += (p - 1) // mid + 1
            
            if hours <= h:
                maxT = mid
            else:
                minT = mid + 1
        return minT