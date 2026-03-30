class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj = defaultdict(list)
        for pre, crs in prerequisites:
            adj[crs].append(pre)

        def dfs(crs, pre):
            if crs in visited:
                return False
            if pre == crs:
                return True
            visited.add(crs)
            for nxt in adj[crs]:
                if dfs(nxt, pre):
                    return True
            return False

        
        ans = []
        for q in queries:
            u1, u2 = q
            visited = set()
            if dfs(u2, u1):
                ans.append(True)
            else:
                ans.append(False)
        return ans