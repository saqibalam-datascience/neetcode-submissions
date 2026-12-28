import math
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        ans = []
        min_heap = []
        heapq.heapify(min_heap)
        for point in points:
            distance = math.sqrt((point[0]**2)+(point[1]**2))
            heapq.heappush(min_heap, (-distance,point[0], point[1]))
            if len(min_heap)>k:
                heapq.heappop(min_heap)
        
        while min_heap:
            p = heapq.heappop(min_heap)
            ans.append([p[1],p[2]])

        return ans

