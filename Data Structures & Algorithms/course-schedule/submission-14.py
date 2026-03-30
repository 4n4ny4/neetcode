from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        """
        adj = defaultdict(list)
        for course, prereq in prerequisites:
            adj[course].append(prereq)

        def dfs(crs, visited):
            if crs in visited:
                return False
            visited.add(crs)
            for prereq in adj[crs]:
                if not dfs(prereq, visited):
                    return False
            visited.remove(crs)
            return True


        for c in range(numCourses):
            if not dfs(c, set()):
                return False
        return True


