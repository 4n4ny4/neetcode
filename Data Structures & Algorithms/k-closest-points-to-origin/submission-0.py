import heapq
from math import sqrt
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = list(map(lambda point: sqrt((point[0] - 0)**2 + (point[1] - 0)**2), points))
        heapq.heapify(distances)
        minDistances = []
        for i in range(k):
            minDistances.append(heapq.heappop(distances))
        arr = []
        for point in points:
            if (math.sqrt((point[0] - 0)**2 + (point[1] - 0)**2)) in minDistances:
                arr.append(point)
        return arr