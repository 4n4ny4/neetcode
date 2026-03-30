class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        """
        topological sort algo
        do bfs and then reverse the list?
        """
        adj = defaultdict(list)
        for crs, prereq in prerequisites:
            adj[crs].append(prereq)
        
        def dfs(crs, visiting, visited, path):
            if crs in visiting:
                return False
            if crs in visited:
                return True
        
            visiting.add(crs)
            for prereq in adj[crs]:
                if not dfs(prereq, visiting, visited, path):
                    return False
            visiting.remove(crs)
            visited.add(crs)
            path.append(crs)
            return True
        
        visited = set()
        path = []
        for i in range(numCourses):
            if not dfs(i, set(), visited, path):
                return []
        for i in range(numCourses):
            if i not in path:
                path.append(i)
        return path

            






        