class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        maxWater = (r - l) * (min(heights[r], heights[l]))
        while l < r:
            if heights[l] > heights[r]:
                r -= 1
            elif heights[l] < heights[r]:
                l += 1
            else:
                l += 1
            maxWater = max(maxWater, (r - l) * (min(heights[r], heights[l])))
        return maxWater

