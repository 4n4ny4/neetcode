class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        path = set()
        visited = set()
        adjList = {i:[] for i in range(numCourses)}
        for src, dest in prerequisites:
            adjList[src].append(dest)

        def isCircular(crs):
            if crs in path:
                return False
            if crs in visited:
                return True

            path.add(crs)
            for neighbor in adjList[crs]:
                if not isCircular(neighbor):
                    return False
            path.remove(crs)
            visited.add(crs)
            return True
        for c in range(numCourses):
            if not isCircular(c):
                return False
        return True

            

        

            