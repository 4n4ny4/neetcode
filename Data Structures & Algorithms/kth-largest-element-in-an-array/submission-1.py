import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        self.nums = [num * -1 for num in nums]
        heapq.heapify(self.nums)
        for _ in range(k-1):
            heapq.heappop(self.nums)
        return heapq.heappop(self.nums) * -1
