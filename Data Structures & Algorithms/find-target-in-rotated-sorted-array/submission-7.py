class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        search in a rotated subarray
        - find the min value in the subarray
        - perform binary search from that position
        """
        # find min value
        L, R = 0, len(nums) - 1
        while L < R:
            mid = (L + R) // 2
            if nums[mid] < nums[R]:
                R = mid
            if nums[mid] > nums[R]:
                L = mid + 1
        # at this point nums[L] is the min value
        if nums[L] == target:
            return L
        oneL, oneR = 0, max(L - 1,0)
        twoL, twoR = min(len(nums) - 1, L + 1), len(nums) - 1
        print(oneL, oneR, twoL, twoR)
        if target >= nums[oneL] and target <= nums[oneR]:
            L, R = oneL, oneR
        if target >= nums[twoL] and target <= nums[twoR]:
            L, R = twoL, twoR
        print(L, R)
        while L <= R:
            mid = (L + R) // 2
            if target > nums[mid]:
                L = mid + 1
            if target < nums[mid]:
                R = mid - 1
            if target == nums[mid]:
                return mid
        return -1

