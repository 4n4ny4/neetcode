class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        - implement quick sort with pivots coming from elemns in nums2
        """
        k = 0
        for i in range(m, len(nums1)):
            nums1[i] = nums2[k]
            k += 1
        for j in range(m, len(nums1)):
            curr = j
            while nums1[curr] < nums1[curr-1] and curr >= 1:
                nums1[curr], nums1[curr-1] = nums1[curr-1], nums1[curr]
                curr -= 1
        print(nums1)
            
                    

        