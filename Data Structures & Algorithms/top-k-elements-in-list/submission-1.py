class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {i:[] for i in range(len(nums) + 1)}
        count = {}
        for n in nums:
            if n not in count:
                count[n] = 0
            count[n] += 1
        for key, value in count.items():
            freq[value].append(key)
        
        res = []
        for i in range(len(freq) - 1, -1, -1):
            for m in freq[i]:
                res.append(m)
                if len(res) == k:
                    return res
