class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        adj = defaultdict(list)
        for p1, p2 in trust:
            adj[p1].append(p2)
        
        candidates = []
        for p in range(1, n+1):
            if not adj[p]:
                candidates.append(p)
        if len(candidates) != 1:
            return -1
        candidate = candidates[0]
        print(candidate)
        for p in adj.keys():
            if candidate not in adj[p] and p != candidate:
                return -1
        return candidate
