class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        maxHeap = []
        if a != 0:
            maxHeap.append((a * -1, "a"))
        if b != 0: 
            maxHeap.append((b * -1, "b")) 
        if c != 0:
            maxHeap.append((c *-1, "c")) 
        
        heapq.heapify(maxHeap)
        
        s = []
        while maxHeap:
            freq, char = heapq.heappop(maxHeap)
            if len(s) >= 2 and s[-2] == s[-1] == char:
                if maxHeap:
                    new_freq, new_char = heapq.heappop(maxHeap)
                    s.append(new_char)
                    new_freq += 1
                    heapq.heappush(maxHeap, (freq, char))
                    if new_freq < 0:
                        heapq.heappush(maxHeap, (new_freq, new_char))
                else:
                    break
            else:
                freq += 1
                s.append(char)
                if freq < 0:
                    heapq.heappush(maxHeap, (freq, char))
        return "".join(s)


