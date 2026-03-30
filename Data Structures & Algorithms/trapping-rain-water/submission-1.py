class Solution:
    def trap(self, height: List[int]) -> int:
        """
        goal: return the max area of water that can be trapped
        observations:
        - attempt 1: two pointer with L and R
        - take the min of the heights at L and R and multiply by 1 except if the min is 0, then take the non-zero val to be height
        NAUURRR

        - attempt 2:
        - if height at L + 1 < L or height at R - 1 < R

        recursive strat:
        water at j = min(leftMax, rightMax) - height[j]

        """
        L, R = 0, len(height) - 1
        leftMax, rightMax = height[L], height[R]
        water = 0
        while L < R:
            if leftMax < rightMax:
                L += 1
                leftMax = max(leftMax, height[L])
                water += leftMax - height[L]
            else:
                R -= 1
                rightMax = max(rightMax, height[R])
                water += rightMax - height[R]
        return water

