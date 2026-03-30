class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0
        R = len(heights) - 1
        maxSoFar = 0
        while L < R:
            maxSoFar = max(maxSoFar, min(heights[L], heights[R])* (R - L))
            if heights[L] < heights[R]:
                L += 1
                print("L", L)
            else:
                R -= 1
                print("R", R)
        return maxSoFar
