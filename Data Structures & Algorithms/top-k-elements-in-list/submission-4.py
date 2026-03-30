class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        arr = [[] for _ in range(n + 1)]
        hashmap = {}

        for n in nums:
            hashmap[n] = hashmap.get(n, 0) + 1

        for num in hashmap.keys():
            freq = hashmap[num]
            arr[freq].append(num)

        res = []
        for i in range(len(nums), -1, -1):
            if k == 0:
                return res
            if arr[i]:
                for num in arr[i]:
                    res.append(num)
                    k -= 1
                    if k == 0:
                        return res

        return res
