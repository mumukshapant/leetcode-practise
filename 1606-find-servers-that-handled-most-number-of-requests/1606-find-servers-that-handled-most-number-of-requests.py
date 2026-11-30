import heapq
from sortedcontainers import SortedList

class Solution(object):
    def busiestServers(self, k, arrival, load):

        busy= []
        free= SortedList(range(k)) #creates sorted list with serverIDs from 0 to k-1
        
        count = [0] * k

        for i, (start, duration) in enumerate(zip(arrival, load)):

            # Release servers whose requests have completed
            while busy and busy[0][0] <= start:
                _, serverid = heapq.heappop(busy)
                free.add(serverid)

            # Assign request to the next available server
            if free:
                index = free.bisect_left(i % k)

                if index == len(free):
                    index = 0

                busyid = free.pop(index)

                heapq.heappush(busy, (start + duration, busyid))
                count[busyid] += 1

        # Find the busiest servers
        max_job = max(count)

        return [i for i, n in enumerate(count) if n == max_job]