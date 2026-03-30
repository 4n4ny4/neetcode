class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freqMap = Counter(tasks)
        heap = []
        for task, freq in freqMap.items():
            heap.append(freq * -1)
        heapq.heapify(heap)
        q = deque()
        time = 0
        while heap or q:
            time += 1
            if q and time == q[0][0]:
                _, task_freq = q.popleft()
                heapq.heappush(heap, task_freq)
            if heap:
                task_freq = heapq.heappop(heap)
                task_freq += 1
                if task_freq != 0:
                    q.append((time + n + 1, task_freq))
        return time






