class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        adj = defaultdict(int)
        for p1, p2 in trust:
            adj[p1] -= 1
            adj[p2] += 1

        for cand in adj:
            if adj[cand] == n - 1:
                return cand
        return -1
