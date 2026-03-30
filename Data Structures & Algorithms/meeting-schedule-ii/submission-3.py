"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        events = defaultdict(int)
        for i in intervals:
            events[i.start] += 1
            events[i.end] -= 1
        res = 0
        active = 0
        for t in sorted(events.keys()):
            active += events[t]
            res = max(res, active)
        return res

            


        



