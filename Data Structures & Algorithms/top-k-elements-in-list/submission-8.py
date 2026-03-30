class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # bucket sort

        # store the nums in a freqmap
        freqmap = {}
        for n in nums:
            freqmap[n] = 1 + freqmap.get(n, 0)
        
        # construct a bucket list
        bucketlst = [[] for i in range(len(nums) + 1)]
        for num, freq in freqmap.items():
            bucketlst[freq].append(num)
        

        # construct the res
        res = []
        for i in range(len(bucketlst) - 1, -1, -1):
            if k == 0:
                return res
            if bucketlst[i]:
                for num in bucketlst[i]:
                    if k == 0:
                        return res
                    res.append(num)
                    k -= 1
        return res
            