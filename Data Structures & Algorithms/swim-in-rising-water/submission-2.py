import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        """
        - at time t, the water level across entire grid is t
        - you may swim horizontally/vertically between two adjacent squares
        if elevation of both squares is less than or equal to t
        - starting from top left square, return the min amt of time to reach
        bottom right square

        strat:
        - construct graph with edges to nodes up, down, left, and right
        - perform dijkstras algo
        - return max value of keys
        """
        minHeap = [[grid[0][0],0,0]]
        visited = set()
        visited.add((0,0))
        while minHeap:
            w1, r1, c1 = heapq.heappop(minHeap)
            if r1 == len(grid) - 1 and c1 == len(grid) -1:
                return w1
            neighbors = [[0,1], [1,0], [0, -1], [-1, 0]]
            for dr, dc in neighbors:
                if dr + r1 >= len(grid) or dc + c1 >= len(grid) or dr + r1 < 0 or dc + c1 < 0 or (dr + r1, dc + c1) in visited:
                    continue
                heapq.heappush(minHeap, [max(w1, grid[dr + r1][dc + c1]), dr + r1, dc + c1])
                visited.add((dr + r1, dc + c1))

