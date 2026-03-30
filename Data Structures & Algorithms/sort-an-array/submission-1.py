class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        h = []
        res = []
        for n in nums:
            heapq.heappush(h, n)
        for i in range(len(nums)):
            res.append(heapq.heappop(h))
        return res