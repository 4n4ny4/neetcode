class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        """
        ceil(sum(piles) // 2) -> try to sum up to this (if you can't then bob wins)
        """
        dp = defaultdict(int)
        def dfs(l, r):
            if l > r:
                return 0
            if (l, r) in dp:
                return dp[(l, r)]
            
            left = piles[l] if (r - l) % 2 else 0
            right = piles[r] if (r - l) % 2 else 0

            dp[(l,r)] = max(left + dfs(l, r-1), right + dfs(l + 1, r))
            return dp[(l,r)]

        return dfs(0, len(piles) - 1) > len(piles) // 2


            
            

