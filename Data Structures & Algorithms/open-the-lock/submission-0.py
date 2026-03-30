class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        q = deque([(0,0,0,0)])
        visited = set()
        size = 0
        directions = [[1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1], [-1,0,0,0], [0,-1,0,0],[0,0,-1,0], [0,0,0,-1]]
        while q:
            rotations = len(q)
            for _ in range(rotations):
                a, b, c, d = q.popleft()
                comb = str(a) + str(b) + str(c) + str(d)
                if comb in deadends:
                    continue
                if comb == target:
                   return size
                visited.add((a, b, c, d))
                for da, db, dc, dd in directions:
                    na, nb, nc, nd = (da + a) % 10, (db + b) % 10, (dc + c) % 10, (dd + d) % 10
                    if (na, nb, nc, nd) in visited:
                        continue
                    q.append((na, nb, nc, nd))
                    visited.add((na, nb, nc, nd))

            size += 1
        return -1


