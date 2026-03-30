class Solution:
    def tribonacci(self, n: int) -> int:

        if n == 0:
            return 0
        if n == 1 or n == 2:
            return 1
        cache = [0] * (n+1)
        cache[1] = 1
        cache[2] = 1
        for i in range(3, len(cache)):
            cache[i] = cache[i-1] + cache[i-2] + cache[i-3]
        return cache[len(cache) - 1]