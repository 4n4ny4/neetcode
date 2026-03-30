class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj = defaultdict(list)
        for prereq, crs in prerequisites:
            adj[crs].append(prereq)
        def dfs(crs, visited, target):
            if crs in visited:
                return False
            if crs == target:
                return True
            for prereq in adj[crs]:
                if dfs(prereq, visited, target):
                    return True
            visited.add(crs)
            return False
        res = []
        for prereq, crs in queries:
            if not dfs(crs, set(), prereq):
                res.append(False)
            else:
                res.append(True)
        return res
            
            
