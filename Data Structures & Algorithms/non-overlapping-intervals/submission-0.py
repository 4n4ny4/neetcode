class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        count = 0
        prev = intervals[0]
        for i in range(1, len(intervals)):
            if prev[1] > intervals[i][0]:
                count += 1
                prev[1] = min(prev[1], intervals[i][1])
            else:
                prev = intervals[i]
        return count
