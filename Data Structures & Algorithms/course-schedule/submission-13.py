class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        looking for cycles

        """
        
        def dfs(crs, visiting, visited):
            if crs in visited:
                return True
            if crs in visiting:
                return False
            visiting.add(crs)
            for prereq in adj[crs]:
                if not dfs(prereq, visiting, visited):
                    return False
            visiting.remove(crs)
            visited.add(crs)
            return True

    


        adj = defaultdict(list)
        visited = set()
        for course, prereq in prerequisites:
            adj[course].append(prereq)
        
        for i in range(numCourses):
            if not dfs(i, set(), visited):
                return False
        return True
           
        
       



            