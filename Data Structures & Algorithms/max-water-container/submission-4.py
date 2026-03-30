class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        container height = min value * diff in indices
        """
        l, r = 0, len(heights) - 1
        vol = 0
        maxVol = 0
        while l < r:
            vol = min(heights[l], heights[r]) * (r - l)
            maxVol = max(vol, maxVol)
            lvol, rvol = 0, 0
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return maxVol