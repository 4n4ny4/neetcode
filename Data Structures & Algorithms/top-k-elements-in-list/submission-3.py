class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {i:[] for i in range(len(nums) + 1)}
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        print(count)
        for key,val in count.items():
            freq[val].append(key)
        res = []
        for r in range(len(freq) - 1, -1, -1):
            for n in freq[r]:
                res.append(n)
                if len(res) == k:
                    return res
            
