class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        countmap = defaultdict(int)
        for n in nums:
            if len(countmap) <= 2:
                countmap[n] += 1
                continue
            countmap[n] += 1
            newmap = defaultdict(int)
            for num, freq in countmap.items():
                if freq > 1:
                    newmap[num] = countmap[num] - 1
            countmap = newmap
        
        res = []
        print(countmap)
        size = len(nums)
        for num in countmap.keys():
            cnt = 0
            for n in nums:
                if n == num:
                    cnt += 1
            if cnt > (size//3):
                res.append(num)
            
            
    
        return res