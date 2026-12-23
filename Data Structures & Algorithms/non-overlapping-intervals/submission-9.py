class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0

        intervals.sort()

        count = 0
        currR = intervals[0][1]
        for i in range(1, len(intervals)):
            if intervals[i][0] >= currR:
                currR = max(currR, intervals[i][1])
            else:
                count += 1
                currR = min(currR, intervals[i][1])
        return count