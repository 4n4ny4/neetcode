class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict = {}
        for n in nums:
            if n not in dict:
                dict[n] = 0
            dict[n] += 1
        minHeap = []
        for key, val in dict.items():
            print(key)
            print(val)
            heapq.heappush(minHeap, (-val, key))
        res = []
        for i in range(k):
            r = heapq.heappop(minHeap)
            res.append(r[1])
        return res
