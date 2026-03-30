import heapq
class KthLargest:

# when working with the heapq class, we have to access 0th index to get min/max
# and we don't assume buffer in the beg
# only assume such things if implementing heap manually
    def __init__(self, k: int, nums: List[int]):
        # put nums in the form of a heap
        self.heap, self.k = nums, k
        heapq.heapify(self.heap)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)
    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
        
