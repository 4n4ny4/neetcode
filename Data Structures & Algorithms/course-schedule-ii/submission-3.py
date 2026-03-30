class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        inedges = defaultdict(int)
        for crs, prereq in prerequisites:
            adj[prereq].append(crs)
            inedges[crs] += 1
        schedule = []

        starts = [crs for crs in range(numCourses) if inedges[crs] == 0]
        def dfs(crs, visited, visiting):
            if crs in visited:
                return True
            if crs in visiting:
                return False
            visiting.add(crs)
            for nxt in adj[crs]:
                if not dfs(nxt, visited, visiting):
                    return False
            visiting.remove(crs)
            visited.add(crs)
            schedule.append(crs)
            return True
        
        for s in starts:
            if not dfs(s, set(), set()):
                return []
        return schedule[::-1]

            
            
