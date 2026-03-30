class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        """
        - given: 
            - x and y, end of length n
            - i, j, k -  indices
            - goal: return max sum that can be obtained by finding three different 
            indices that don't have same val
        
        - strat:
        keep a heap of len 3

        """
        arr = list(zip(x, y))
        arr.sort(key=lambda j: j[0])
        print(arr)
        h = []
        i = 0
        while i < len(arr):
            maxY = arr[i][1]
            while i + 1 < len(arr) and arr[i][0] == arr[i+1][0]:
                if arr[i+1][1] > arr[i][1]:
                    maxY = max(arr[i+1][1], maxY)
                i += 1
            if len(h) < 3:
                heapq.heappush(h, maxY)
            else:
                if h[0] < maxY:
                    heapq.heappop(h)
                    heapq.heappush(h, maxY)
            i += 1
        return sum(h) if len(h) == 3 else -1
                
        
                
            



        