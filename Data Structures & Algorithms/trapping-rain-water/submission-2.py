class Solution:
    def trap(self, height: List[int]) -> int:
        L, R = 0, len(height) - 1
        maxL, maxR = height[L], height[R]
        res = 0
        while L < R:
            if maxL < maxR:
                L += 1
                if maxL - height[L] > 0:
                    res += maxL - height[L]
                maxL = max(maxL, height[L])
            else:
                R -= 1
                if maxR - height[R] > 0:
                    res += maxR - height[R]
                maxR = max(maxR, height[R])
        return res
