class Solution:
    def trap(self, height: List[int]) -> int:
        maxLefts = [0] * len(height)
        maxRights = [0] * len(height)
        maxL, maxR = 0, 0
        for i in range(1, len(height)):
            maxL = max(maxL, height[i-1])
            maxLefts[i] = maxL

        for i in range(len(height) - 2, -1, -1):
            maxR = max(maxR, height[i+1])
            maxRights[i] = maxR
        water = 0
        print(maxLefts)
        print(maxRights)
        for j in range(len(height)):
            toadd = min(maxLefts[j], maxRights[j]) - height[j]
            if toadd > 0:
                water += toadd
        return water
        
