"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        intervals.sort(key = lambda x: x.start)

        overlapping = [(intervals[0].end, intervals[0].start)]
        maxRooms = 1
        for i in range(1, len(intervals)):
            while overlapping and intervals[i].start >= overlapping[0][0]:
                heapq.heappop(overlapping)
            heapq.heappush(overlapping, (intervals[i].end, intervals[i].start))

            maxRooms = max(maxRooms, len(overlapping))
        return maxRooms