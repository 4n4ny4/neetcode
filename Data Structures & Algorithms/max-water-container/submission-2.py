class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L, R = 0, len(heights) - 1
        maxVol = -1
        while L < R:
            vol = (R - L) * min(heights[R],heights[L])
            maxVol = max(vol, maxVol)
            if heights[R] > heights[L]:
                L+=1
            else:
                R-=1
        return maxVol