class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {i:[] for i in range(len(nums) + 1)}
        count = {}
        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for key, val in count.items():
            freqMap[val].append(key)
        res = []
        for i in range(len(freqMap) - 1, -1, -1):
            for c in freqMap[i]:
                res.append(c)
                if len(res) == k:
                    return res
