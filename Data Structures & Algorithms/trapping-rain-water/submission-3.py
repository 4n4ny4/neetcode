class Solution:
    def trap(self, height: List[int]) -> int:
        """
        - can find out how much water can be in a specific pos by fidning highest point on left and right sides before heights start decreasing
        - 
        """
        h = 0
        for i in range(len(height)):
            l, r = 0, len(height) - 1
            l = max(height[:i+1])
            r = max(height[i:])
            h += min(l, r) - height[i]
        return h
            