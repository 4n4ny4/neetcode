class Solution:
    def merge(self, l1, l2):
        if not l1:
            return l2
        elif not l2:
            return l1
        else:
            res = []
            i, j = 0, 0
            while i < len(l1) and j < len(l2):
                if l1[i] < l2[j]:
                    res.append(l1[i])
                    i += 1
                else:
                    res.append(l2[j])
                    j += 1
            while i < len(l1):
                res.append(l1[i])
                i += 1
            while j < len(l2):
                res.append(l2[j])
                j += 1
            return res

    def sortArray(self, nums: List[int]) -> List[int]:
        if not nums or len(nums) == 1:
            return nums
        mid = len(nums) // 2
        lst1 = self.sortArray(nums[:mid])
        lst2 = self.sortArray(nums[mid:])
        return self.merge(lst1, lst2)
        