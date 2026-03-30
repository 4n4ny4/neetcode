class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        if len(intervals) <= 1:
            return intervals
        s, e = intervals[0][0], intervals[0][1]
        for start, end in intervals[1:]:
            if start > e:
                res.append((s, e))
                s = start
                e = end
            else:
                s = min(s, start)
                e = max(e, end)
        res.append((s,e))
        return res
                



                