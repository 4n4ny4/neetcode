class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        hashmap = {i:[] for i in range(numCourses)}
        # build an adjacency list
        for crs, pre in prerequisites:
            hashmap[crs].append(pre)
        visited = set()
        def containsCycle(crs):
            if hashmap[crs] == []:
                return True
            if crs in visited:
                return False
            visited.add(crs)
            for pre in hashmap[crs]:
                if not containsCycle(pre):
                    return False
            visited.remove(crs)
            hashmap[crs] = []
            return True
            
        for crs in range(numCourses):
            if not containsCycle(crs):
                return False
        return True
        