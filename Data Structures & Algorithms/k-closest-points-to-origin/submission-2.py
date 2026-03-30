import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        nums = [(point[1]**2+point[0]**2, point) for point in points]
        heapq.heapify(nums)
        res = []
        for i in range(k):
            point = heapq.heappop(nums)
            res.append(point[1])
        return res


