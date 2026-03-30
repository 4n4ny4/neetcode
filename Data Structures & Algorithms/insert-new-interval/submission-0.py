class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        """
        - three options:
        - interval is entriely separate between 2 alr existing intervals
        - interval is within an already existing interval
        - interval merges multiple together
        """
        res = []
        for i in range(len(intervals)):
            if intervals[i][0] > newInterval[1]:
                res.append(newInterval)
                return res + intervals[i:]
            if intervals[i][1] < newInterval[0]:
                res.append(intervals[i])
            else:
                newInterval =[min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
        res.append(newInterval)
        return res

        
            
                