class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        def parition(l, r):
            # [2,3,1,5,4]
            pivot = nums[r]
            i = l
            for j in range(l, r):
                if nums[j] < pivot:
                    nums[i], nums[j] = nums[j], nums[i]
                    i +=1
            nums[i], nums[r] = nums[r], nums[i]
            return i
        
        l, r = 0, len(nums) - 1
        while l != r:
            idx = parition(l, r)
            if idx == len(nums) - k:
                return nums[idx]
            if idx > len(nums) - k:
                r = idx - 1
            else:
                l = idx + 1
                
        return nums[l]

            

