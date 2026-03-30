class Solution:
    def reorganizeString(self, s: str) -> str:
        """
        store the frequencies and character of each in a heap
        [(3, 'a'), (2, 'b)]
        queue = to store the characters on break
        keep pos counter

        """
        count = Counter(s)
        heap = []
        for c, freq in count.items():
            heap.append((freq * -1, c))
        heapq.heapify(heap)
        q = deque() # (new_pos, freq, c)
        pos = 0
        res = ""
        while q or heap:
            if pos >= len(s):
                return ""
            if q and q[0][0] <= pos:
                new_pos, freq, c = q.popleft()
                heapq.heappush(heap, (freq, c))
            if heap:
                freq, c = heapq.heappop(heap)
                res += c
                freq += 1
                if freq != 0:
                    q.append((pos + 2, freq, c))
            pos += 1
        return res if len(res) == len(s) else ""




        