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
        ints = []
        for i in intervals:
            ints.append((i.start, 1))
            ints.append((i.end, -1))

        ints.sort()
        print(ints)
        active = 0
        maxCount = 0
        for e, a in ints:
            active += a
            maxCount = max(maxCount, active)
            print(maxCount)
        return maxCount
        
