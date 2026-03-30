from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1  

        m, n = len(nums1), len(nums2)
        L, R = 0, m

        while L <= R:
            partition1 = (L + R) // 2
            partition2 = (m + n + 1) // 2 - partition1

            maxLeft1 = -float('inf') if partition1 == 0 else nums1[partition1 - 1]
            maxLeft2 = -float('inf') if partition2 == 0 else nums2[partition2 - 1]
            minRight1 = float('inf') if partition1 == m else nums1[partition1]
            minRight2 = float('inf') if partition2 == n else nums2[partition2]

            if maxLeft1 <= minRight2 and maxLeft2 <= minRight1:
                if (m + n) % 2 == 1:  
                    return max(maxLeft1, maxLeft2)
                else:  
                    return (max(maxLeft1, maxLeft2) + min(minRight1, minRight2)) / 2

            elif maxLeft1 > minRight2:  
                R = partition1 - 1
            else:  
                L = partition1 + 1
