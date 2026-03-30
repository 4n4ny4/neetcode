"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        """
        return min 
        """
        if not intervals:
            return 0
        days = 0
        intervals.sort(key=lambda x: x.start)
        endDates = [intervals[0].end] # maps of days to end date of last one
        for i in range(1, len(intervals)):
            minDay = -1
            minDistance = float('inf')
            for j, prevEnd in enumerate(endDates):
                if prevEnd <= intervals[i].start:
                    if abs(intervals[i].start - prevEnd) < minDistance:
                        minDistance = abs(intervals[i].start - prevEnd)
                        minDay = j
            if minDistance == float('inf'):
                endDates.append(intervals[i].end)
                days += 1
            else:
                endDates[minDay] = intervals[i].end
        return len(endDates)

                    
        

