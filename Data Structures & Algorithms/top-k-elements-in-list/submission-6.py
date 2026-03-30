class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        - construct a hashmap to store frequency values
        - create an array of length n (length of nums) with n empty arrays inside
        - use the index of the array as the frequency and append the corresponding numbers with those frequencies to the array
        - starting from the end of the array, continue adding numbers to a res array until len(res) == k
        """
        hashmap = {}
        for n in nums:
            hashmap[n] = hashmap.get(n, 0) + 1
        n = len(nums)
        arr = [[] for _ in range(n + 1)]
        for num, freq in hashmap.items():
            arr[freq].append(num)
        res = []
        for i in range(len(arr) - 1, -1, -1):
            for num in arr[i]:
                if len(res) == k:
                    return res
                res.append(num)
        return res
