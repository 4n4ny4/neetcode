class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        """
        - interval is separate
        - interval is overlapping
        """   
        res = []
        added = False
        for start, end in intervals:
            if end < newInterval[0]:
                res.append([start, end])
            elif start > newInterval[1]:
                if not added:
                    res.append([newInterval[0], newInterval[1]])
                res.append([start, end])
                added = True
            else:
                newInterval[1] = max(end, newInterval[1])
                newInterval[0] = min(start, newInterval[0])
        if not added:
            res.append(newInterval)
        return res
                
