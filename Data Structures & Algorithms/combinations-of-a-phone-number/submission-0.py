class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        """
        """
        hashmap = defaultdict(list)
        start = ord('a')
        for i in range(2, 10):
            if i == 7 or i == 9:
                hashmap[i] = [chr(start), chr(start + 1), chr(start + 2), chr(start + 3)]
                start += 4
            else:
                hashmap[i] = [chr(start), chr(start + 1), chr(start + 2)]
                start += 3

        combs = []
        comb = []
        if not digits:
            return []
        def dfs(i):
            if i >= len(digits):
                combs.append("".join(comb))
                return
            for letter in hashmap[int(digits[i])]:
                comb.append(letter)
                dfs(i+1)
                comb.pop()
        dfs(0)
        return combs