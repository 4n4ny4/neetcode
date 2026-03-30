class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        h = defaultdict(list)
        h = {
            2: "abc",
            3: "def",
            4: "ghi",
            5: "jkl",
            6: "mno",
            7: "pqrs",
            8: "tuv",
            9: "wxyz"
        }

        def dfs(i, curr):
            if i == len(digits):
                string = "".join(curr)
                if string:
                    res.append(string)
                return
    
            for j in h[int(digits[i])]:
                curr.append(j)
                dfs(i + 1, curr)
                curr.pop()
        dfs(0, [])
        return res

            
                                                                                                                                                                                                                                                                                                                                                                                            
