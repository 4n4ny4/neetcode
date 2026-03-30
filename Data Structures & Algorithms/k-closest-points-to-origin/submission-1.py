import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minDistances = []
        for point in points:
            minDistances.append((point[0] ** 2 + point[1] ** 2, point[0], point[1]))
        heapq.heapify(minDistances)
        res = []
        print(minDistances)
        for i in range(k):
            _, x, y = heapq.heappop(minDistances)
            res.append((x,y))
        return res