class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        leftMax, rightMax = height[0], height[len(height) - 1]
        water = 0
        while l < r:
            if leftMax < rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                water += max(leftMax - height[l],0)
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                water += max(rightMax - height[r],0)
        return water