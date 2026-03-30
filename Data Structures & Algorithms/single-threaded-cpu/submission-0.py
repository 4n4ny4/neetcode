class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        """
        construct hashmap of enque time being key and processing time being value
        heap - holds tasks ready for processing (minheap)
        queue - holds tasks that are idle
        keep time variable
        """
        time = 0
        q = []
        heap = []
        res = []
        heapq.heapify(heap)
        for i in range(len(tasks)):
            enque, process = tasks[i]
            q.append((enque, process, i))
        q = deque(sorted(q, key = lambda x : x[0]))
        while q or heap:
            while q and time >= q[0][0]:
                enque, process, i = q.popleft()
                heapq.heappush(heap, (process, i))
            if heap:
                process, i = heapq.heappop(heap)
                res.append(i)
                time += process
            else:
                time = q[0][0]
        return res



        



