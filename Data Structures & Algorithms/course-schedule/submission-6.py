class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        path = set()
        checked = set()
        adjList = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            adjList[crs].append(pre)
        
        def isCircular(crs):
            if crs in path:
                return True
            if crs in checked:
                return False
            path.add(crs)
            for neighbor in adjList[crs]:
                if isCircular(neighbor):
                    return True
            path.remove(crs)
            checked.add(crs)
            return False

        for crs in adjList:
            if isCircular(crs):
                return False
        return True
                
            
            
                
            

        

            