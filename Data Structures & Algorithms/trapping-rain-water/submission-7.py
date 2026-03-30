class Solution:
    def trap(self, height: List[int]) -> int:
        """
        keep pointer l and r on both sides of array

        """
        l, r = 0, len(height) - 1
        maxL = height[l]
        maxR = height[r]
        water = 0
        while l < r:
            maxR = max(maxR, height[r])
            maxL = max(maxL, height[l])
            h = min(maxL, maxR)
            if maxR > maxL:
                w = max(0, h - height[l])
                water += w
                l += 1
            else:
                w = max(0, h - height[r])
                water += w
                r -= 1
        return water
        




