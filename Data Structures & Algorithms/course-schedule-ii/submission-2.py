class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        inedges = defaultdict(int)
        for crs, prereq in prerequisites:
            adj[prereq].append(crs)
            inedges[crs] += 1
        schedule = []

        starts = [crs for crs in range(numCourses) if inedges[crs] == 0]
        def dfs(crs, visited):
            if crs in visited:
                return False
            visited.add(crs)
            for nxt in adj[crs]:
                if not dfs(nxt, visited):
                    return False
            visited.remove(crs)
            schedule.append(crs)
            return True
        
        for s in starts:
            if not dfs(s, set()):
                return []
        return schedule[::-1]

            
            
