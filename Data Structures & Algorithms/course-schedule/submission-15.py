from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        """
        adj = defaultdict(list)
        for course, prereq in prerequisites:
            adj[course].append(prereq)

        def dfs(crs, visited, visiting):
            if crs in visiting:
                return False
            if crs in visited:
                return True
            visiting.add(crs)
            for prereq in adj[crs]:
                if not dfs(prereq, visited, visiting):
                    return False
            visiting.remove(crs)
            visited.add(crs)
            return True


        for c in range(numCourses):
            if not dfs(c, set(), set()):
                return False
        return True


