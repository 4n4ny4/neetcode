class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        """
        two heaps
        strat: create heap of capcity size and anothe heap that holds all initially
        - if ever exceed capcity size, we return false
        keep distance counter
        - put into min heap (from, to, size)
        - if from == distance counter, add to capcity heap
        - if to == distance counter, remove from capcity heap
        """
        initial = []
        for trip in trips:
            numPpl, fr, to = trip
            initial.append((fr, numPpl))
            initial.append((to, -numPpl))
        heapq.heapify(initial)
        size = 0

        distance = 0
        while initial:
            print("distance", distance)
            while initial and initial[0][0] == distance:
                dist, ppl = heapq.heappop(initial)
                size += ppl
            if size > capacity:
                return False
            if initial:
                distance = initial[0][0]
            print("size", size)
        return True
            
                
            
