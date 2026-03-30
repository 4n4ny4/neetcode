class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        starts = []
        visited = set()
        for n in nums:
            visited.add(n)
            if n - 1 in visited:
                continue
            starts.append(n)
        maxLength = 0
        for n in starts:
            length = 1
            while n + 1 in visited:
                length += 1
                n += 1
            maxLength = max(maxLength, length)
        return maxLength

       

